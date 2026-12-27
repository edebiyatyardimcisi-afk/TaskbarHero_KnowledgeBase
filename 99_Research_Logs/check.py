"""Yerel kaynak kimliklerini ve dosyaları doğrular. Ağ erişimi yapmaz."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
errors = []
for path in root.rglob("*.json"):
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        errors.append(f"{path}: {exc}")

for path in root.rglob("*.csv"):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if rows and any(None in r or any(v is None for v in r.values()) for r in rows):
        errors.append(f"{path}: sütun sayısı uyuşmuyor")
    if rows and "source_id" in rows[0] and path.name != "ARCHIVE_LINKS.csv" and len({r["source_id"] for r in rows}) != len(rows):
        errors.append(f"{path}: yinelenen kaynak kimliği")
    if path.name == "BASARIMLAR.csv" and (len(rows) != 56 or len({r['ad'] for r in rows}) != 56):
        errors.append(f"{path}: başarım sayısı veya adları uyuşmuyor")

for path in (p for p in root.rglob("*") if p.suffix in {".md", ".json", ".csv"}):
    text = path.read_text(encoding="utf-8-sig")
    if re.search(r"https?://|\[[^\]]+\]\([^)]+\)", text):
        errors.append(f"{path}: bağlantı bulundu")

log = root / "99_Research_Logs"
reviewed = set(json.loads((log / "reviewed_pages.json").read_text(encoding="utf-8")))
failures = set(json.loads((log / "access_failures.json").read_text(encoding="utf-8")))
archive_manifest = root / "22_Structured_Data/ARCHIVE_MANIFEST.csv"
with archive_manifest.open(encoding="utf-8-sig", newline="") as f:
    archive_rows = list(csv.DictReader(f))
archive_ids = {r["source_id"] for r in archive_rows if r["source_id"].startswith("tr~")}
manifest_ids = {r["source_id"] for r in archive_rows}
with (root / "22_Structured_Data/ARCHIVE_LINKS.csv").open(encoding="utf-8-sig", newline="") as f:
    link_rows = list(csv.DictReader(f))
link_edges = {(r["source_id"], r["target_source_id"]) for r in link_rows}
link_counts = {}
for source, target in link_edges:
    link_counts[source] = link_counts.get(source, 0) + 1
with (root / "22_Structured_Data/url_inventory.csv").open(encoding="utf-8-sig", newline="") as f:
    inventory = {r["source_id"]: r for r in csv.DictReader(f)}
if not reviewed <= inventory.keys() or not failures <= inventory.keys() or not (reviewed & failures) <= archive_ids:
    errors.append("İnceleme ve erişim kayıtları envanterle uyuşmuyor")
archive_summary = json.loads((root / "22_Structured_Data/ARCHIVE_SUMMARY.json").read_text(encoding="utf-8"))
initial_source_list = set((log / "original_tr_source_ids.txt").read_text(encoding="utf-8").splitlines())
current_source_list = set((log / "current_tr_source_ids.txt").read_text(encoding="utf-8").splitlines())
site_map = set(json.loads((log / "sitemap_urls.json").read_text(encoding="utf-8")))
if (len(archive_rows) != archive_summary["archive_html_pages"]
        or len({r["archive_path"] for r in archive_rows}) != len(archive_rows)
        or len(manifest_ids) != len(archive_rows)
        or len(archive_ids) != archive_summary["canonical_turkish_pages"]
        or len(initial_source_list) != archive_summary["initial_turkish_url_count"]
        or initial_source_list - archive_ids
        or len(archive_ids - initial_source_list) != archive_summary["archive_routes_beyond_initial_list"]
        or len(current_source_list) != archive_summary["provided_turkish_url_count"]
        or current_source_list - archive_ids
        or len(archive_ids - current_source_list) != archive_summary["archive_routes_beyond_provided_list"]
        or sum(r["source_id"] in site_map for r in archive_rows if r["source_id"].startswith("tr~")) != archive_summary["sitemap_matched_pages"]
        or len(link_edges) != len(link_rows) or len(link_edges) != archive_summary["internal_link_edges"]
        or any(source not in manifest_ids for source, _ in link_edges)
        or any(target.startswith("tr~") and target not in inventory for _, target in link_edges)
        or any(int(r["related_count"]) != link_counts.get(r["source_id"], 0) for r in archive_rows)):
    errors.append("Yerel HTML arşiv manifesti veya sayaçları uyuşmuyor")
ui_counts = Counter()
ui_pages_with_filters = 0
for row in archive_rows:
    controls = json.loads(row["ui_control_counts"])
    ui_counts.update(controls)
    ui_pages_with_filters += bool(controls.get("data-table-filter"))
ui_data = json.loads((root / "17_UI_UX/ETKILESIM_VERI.json").read_text(encoding="utf-8"))
if (ui_data.get("archive_html_pages") != len(archive_rows)
        or ui_data.get("pages_with_filter_panel") != ui_pages_with_filters
        or ui_data.get("controls") != dict(sorted(ui_counts.items()))
        or archive_summary.get("ui_pages_with_filter_panel") != ui_pages_with_filters
        or archive_summary.get("ui_control_counts") != dict(sorted(ui_counts.items()))):
    errors.append("Arayüz kontrol sayımları manifest ve arşiv özetiyle uyuşmuyor")
runtime = json.loads((root / "17_UI_UX/ETKILESIM_RUNTIME_KANITI.json").read_text(encoding="utf-8"))
drop = runtime.get("drop_finder", {})
drop_tables = drop.get("tables", [])
pages = runtime.get("unique_filter_pages", [])
page_panels = [panel for page in pages for panel in page.get("panels", [])]
totals = runtime.get("totals", {})
if (len(drop_tables) != 2 or len(pages) != 8 or len(page_panels) != 11
        or sum(row.get("filter_combinations", 0) for row in drop_tables) != 460
        or sum(row.get("sort_configurations", 0) for row in drop_tables) != 5
        or sum(row.get("filter_combinations", 0) for row in page_panels) != 490
        or sum(row.get("sort_configurations", 0) for row in page_panels) != 34
        or totals.get("unique_pages") != 10 or totals.get("filter_panels") != 13
        or totals.get("filter_combinations") != 950 or totals.get("sort_configurations") != 39
        or totals.get("search_one_match_passes") != 13 or totals.get("search_no_match_passes") != 13
        or totals.get("reset_passes") != 13 or not totals.get("passed")
        or any(not row.get("passed") or not row.get("search_one_match")
               or not row.get("search_no_match") or not row.get("reset_restored_visibility_and_order")
               for row in [*drop_tables, *page_panels])
        or not runtime.get("farming_planner", {}).get("runtime_verified")
        or not runtime.get("farming_planner", {}).get("passed")
        or runtime.get("farming_planner", {}).get("row_count") != 120
        or runtime.get("farming_planner", {}).get("checks", {}).get("max_level_filter_expected_visible_rows") != 56
        or runtime.get("farming_planner", {}).get("checks", {}).get("difficulty_filter_normal_expected_visible_rows") != 30
        or not all(runtime.get("farming_planner", {}).get("checks", {}).get(key) for key in (
            "fixed_time_and_xp_gold_bonus_math", "hp_proportional_time_for_all_rows",
            "gold_mode_descending_order", "reset_defaults_and_visible_rows",
            "isolated_profile_local_storage_saved_reset_values"))):
    errors.append("Seçilmiş arayüz çalışma zamanı kanıtı uyuşmuyor")
cube = json.loads((root / "15_Crafting/KUP_TABLOLARI.json").read_text(encoding="utf-8"))
if any(len(cube[k]) != n for k, n in {"uretim": 8, "sentez": 9, "sentez_tarifleri": 8,
                                      "sokum_maliyeti": 10, "dereceler": 10, "sunum": 10}.items()):
    errors.append("Küp tablosu kayıt sayıları uyuşmuyor")
pets = json.loads((root / "23_Pets/TUM_EVCIL_HAYVANLAR.json").read_text(encoding="utf-8"))["evcil_hayvanlar"]
if len(pets) != 8 or len({p["ad"] for p in pets}) != 8:
    errors.append("Evcil hayvan kayıtları uyuşmuyor")
swords = json.loads((root / "05_Items/KILIC_ILERELEME.json").read_text(encoding="utf-8"))
if (len(swords["seviye_adlari"]) != 20 or len({r[0] for r in swords["seviye_adlari"]}) != 20
        or sum(swords["nadirlik_sayilari"].values()) != swords["kayit_sayisi"]):
    errors.append("Kılıç ilerleme tablosu uyuşmuyor")
for name, count in (("KALKAN", 20), ("YUZUK", 19)):
    rows = json.loads((root / f"05_Items/{name}_ADLANDIRILMIS_SEVIYELER.json").read_text(encoding="utf-8"))["adlandirilmis_seviyeler"]
    if len(rows) != count or len({r["id"] for r in rows}) != count:
        errors.append(f"{name}: seviye kayıtları uyuşmuyor")
for code, difference in ((1104, 0), (1105, 3), (1208, 32)):
    stage = json.loads((root / f"11_Maps/stage_{code}_VERI.json").read_text(encoding="utf-8"))
    lineup_count = sum(n["sayi"] for n in stage["dizilim"])
    if abs(lineup_count - stage["asama"]["ozet_oldurme"]) != difference:
        errors.append(f"{code}: düşman dizilim ve öldürme özeti uyuşmuyor")
for ident, slug in ((10041, "orc"), (10042, "orc_warrior"), (10051, "skeleton")):
    enemy = json.loads((root / f"09_Enemies/enemy_{ident}_{slug}.json").read_text(encoding="utf-8"))
    counts = [row["sayi"] for row in enemy["bolum_gorunumleri"]]
    if len(counts) != 13 or enemy["en_yuksek_gosterilen_farm"]["oldurme_bolum"] != max(counts):
        errors.append(f"{ident}: düşman bölümleri veya farm örneği uyuşmuyor")
skills = json.loads((root / "04_Skills/SECILI_YETENEK_OLCEKLEMELERI.json").read_text(encoding="utf-8"))["yetenekler"]
if len(skills) != 3 or len({s["id"] for s in skills}) != 3 or any(len(s["duzey_degerleri"]) != 10 for s in skills):
    errors.append("Seçili yetenek ölçeklemeleri uyuşmuyor")
amulet = json.loads((root / "05_Items/AMULET_KATEGORI_VERI.json").read_text(encoding="utf-8"))
if (len(amulet["adlandirilmis_seviye"]) != 19 or len({x[2] for x in amulet["adlandirilmis_seviye"]}) != 19
        or sum(amulet["nadirlik_sayilari"].values()) != amulet["toplam_kayit"]):
    errors.append("Muska kategori tablosu uyuşmuyor")
for name in ("CIZME_KATEGORI_VERI", "MIĞFER_KATEGORISI"):
    category = json.loads((root / f"05_Items/{name}.json").read_text(encoding="utf-8"))
    ids = [row[2] for row in category["adlandirilmis_seviyeler"]]
    if len(ids) != 20 or len(set(ids)) != 20 or sum(category["nadirlik_sayilari"].values()) != 292:
        errors.append(f"{name}: seviye veya nadirlik kayıtları uyuşmuyor")
weapons = json.loads((root / "05_Items/SILAH_KATEGORILERI.json").read_text(encoding="utf-8"))
if (len(weapons["kategoriler"]) != 3 or any(v["toplam_kayit"] != 292 or len(v["adlandirilmis_seviyeler"]) != 20
                                             or len({r[2] for r in v["adlandirilmis_seviyeler"]}) != 20
                                             for v in weapons["kategoriler"].values())
        or sum(weapons["nadirlik_sayilari"].values()) != 292):
    errors.append("Yay, arbalet ve balta tabloları uyuşmuyor")
for path, key, expected in (("11_Maps/TUM_ASAMALAR_ARSIV.json", "asamalar", 120),
                           ("09_Enemies/TUM_CANAVARLAR_ARSIV.json", "canavarlar", 61),
                           ("04_Skills/TUM_YETENEKLER_ARSIV.json", "yetenekler", 214),
                           ("02_Heroes/KAHRAMANLAR_ARSIV_VERISI.json", "kahramanlar", 6),
                           ("05_Items/TUM_KATEGORI_ILERLEME_ARSIV.json", "kategoriler", 20),
                           ("05_Items/TUM_ESYA_AYRINTILARI_ARSIV.json", "esya_ayrintilari", 174)):
    records = json.loads((root / path).read_text(encoding="utf-8"))[key]
    if len(records) != expected or any(not row.get("tables") for row in records):
        errors.append(f"{path}: arşiv kaydı veya tablo sayısı uyuşmuyor")
    ids = [row["id"] for row in records if row.get("id") is not None]
    if len(ids) != len(set(ids)):
        errors.append(f"{path}: yinelenen kimlik")
drop = json.loads((root / "18_Rewards/DROP_BULUCU_ARSIV_VARYANTLARI.json").read_text(encoding="utf-8"))
if drop["snapshot_sayisi"] != 168 or drop["benzersiz_tablo_kumesi"] != 1 or len(drop["varyantlar"]) != 1:
    errors.append("Drop Bulucu arşiv varyantları uyuşmuyor")
runes = json.loads((root / "07_Runes/RUN_AGACI_ARSIV.json").read_text(encoding="utf-8"))["sayfalar"]
if len(runes) != 1 or len(runes[0]["tables"]) != 1 or len(runes[0]["tables"][0]) != 198:
    errors.append("Rün ağacı arşiv tablosu uyuşmuyor")
gear = json.loads((root / "05_Items/TUM_KATEGORI_ILERLEME_ARSIV.json").read_text(encoding="utf-8"))["kategoriler"]
gear_summary = json.loads((root / "05_Items/EKIPMAN_NADIRLIK_OZETI.json").read_text(encoding="utf-8"))
gear_total = sum(int(row[1].replace(",", "")) for category in gear for row in category["tables"][0][1:])
gear_levels = sum(len(category["tables"][1]) - 1 for category in gear)
if gear_total != 5760 or gear_summary["varyant_sayimi"] != gear_total or gear_summary["adlandirilmis_seviye_satiri"] != gear_levels:
    errors.append("Ekipman nadirlik toplamı veya seviye satırları uyuşmuyor")
for key in reviewed & inventory.keys():
    if inventory[key]["review"] != "içerik okundu":
        errors.append(f"{key}: inceleme durumu uyuşmuyor")
with (root / "22_Structured_Data/unreviewed_urls.csv").open(encoding="utf-8-sig", newline="") as f:
    unreviewed = {r["source_id"] for r in csv.DictReader(f)}
if unreviewed != {key for key, row in inventory.items() if row["review"] == "incelenmedi"}:
    errors.append("İncelenmeyen kayıt listesi envanterle uyuşmuyor")
sections = json.loads((root / "22_Structured_Data/section_data.json").read_text(encoding="utf-8"))
expected = {p.relative_to(root).as_posix() for d in root.iterdir()
            if d.is_dir() and d.name[:2].isdigit() and 1 <= int(d.name[:2]) <= 23 and int(d.name[:2]) != 22
            for p in d.rglob("*.json")}
if set(sections) != expected:
    errors.append("Bölüm veri dizini diskteki JSON dosyalarıyla uyuşmuyor")
for name, data in sections.items():
    path = root / name
    if not path.is_file() or json.loads(path.read_text(encoding="utf-8")) != data:
        errors.append(f"{name}: toplu veri güncel değil")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Yerel kontrol başarılı. {len(inventory)} kaynak kimliği, {len(reviewed)} inceleme, {len(failures)} erişim hatası.")
