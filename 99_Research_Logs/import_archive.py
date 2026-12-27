"""Extract table data from the user's local Turkish HTTrack archive."""
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

KB = Path(__file__).resolve().parents[1]
WORKSPACE = KB.parent
ARCHIVE = WORKSPACE / "tbhbilgileri_web" / "taskbarhero.org" / "tr"
LOG = KB / "99_Research_Logs"


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = False
        self.title_bits = []
        self.main_depth = 0
        self.skip_depth = 0
        self.h = None
        self.h_bits = []
        self.headings = []
        self.table = None
        self.row = None
        self.cell = None
        self.tables = []
        self.hrefs = []
        self.controls = Counter()

    def handle_starttag(self, tag, attrs):
        if tag in {"input", "select", "button", "textarea", "details", "summary", "dialog", "form"}:
            self.controls[tag] += 1
        for name, value in attrs:
            if name == "data-table-filter" or name.startswith("data-filter-") or name in {"data-farming-planner", "data-reset"}:
                self.controls[name] += 1
            elif name == "role" and value == "tab":
                self.controls["role:tab"] += 1
        if tag == "title":
            self.title = True
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.hrefs.append(href)
        if tag in {"script", "style", "noscript", "svg"}:
            self.skip_depth += 1
            return
        if self.skip_depth:
            return
        if tag == "main":
            self.main_depth += 1
        if not self.main_depth:
            return
        if tag in {"h1", "h2", "h3"}:
            self.h = tag
            self.h_bits = []
        elif tag == "table":
            self.table = []
            self.tables.append(self.table)
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag in {"td", "th"} and self.row is not None:
            self.cell = []

    def handle_data(self, data):
        text = " ".join(data.split())
        if not text:
            return
        if self.title:
            self.title_bits.append(text)
        if self.main_depth and not self.skip_depth:
            if self.h:
                self.h_bits.append(text)
            if self.cell is not None:
                self.cell.append(text)

    def handle_endtag(self, tag):
        if tag == "title":
            self.title = False
        if tag in {"script", "style", "noscript", "svg"} and self.skip_depth:
            self.skip_depth -= 1
            return
        if self.skip_depth:
            return
        if self.main_depth:
            if tag in {"h1", "h2", "h3"} and self.h == tag:
                self.headings.append((tag, " ".join(self.h_bits)))
                self.h = None
                self.h_bits = []
            elif tag in {"td", "th"} and self.cell is not None:
                self.row.append(" ".join(self.cell))
                self.cell = None
            elif tag == "tr" and self.row is not None:
                self.table.append(self.row)
                self.row = None
            elif tag == "table":
                self.table = None
            elif tag == "main":
                self.main_depth -= 1


def read_page(path):
    raw = path.read_bytes()
    parser = PageParser()
    parser.feed(raw.decode("utf-8", errors="replace"))
    return {
        "title": " ".join(parser.title_bits),
        "headings": parser.headings,
        "tables": parser.tables,
        "hrefs": parser.hrefs,
        "controls": dict(parser.controls),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def source_for(rel, known):
    rel = rel.as_posix()
    if re.fullmatch(r"tools/drops/index[^/]*\.html", rel) and rel != "tools/drops/index.html":
        return "archive~tr/" + rel
    if rel == "index.html":
        route = ""
    elif rel.endswith("/index.html"):
        route = rel[:-len("index.html")]
    else:
        route = rel
    candidate = "tr~" + route
    return candidate if candidate in known or route.endswith("/") or ".html" not in route else "archive~tr/" + rel


def page_record(path, known):
    rel = path.relative_to(ARCHIVE)
    parsed = read_page(path)
    source_id = source_for(rel, known)
    h1 = next((text for tag, text in parsed["headings"] if tag == "h1"), "")
    return {
        "source_id": source_id,
        "archive_path": rel.as_posix(),
        "title": parsed["title"] or h1,
        "h1": h1,
        "headings": [{"tag": tag, "text": text} for tag, text in parsed["headings"]],
        "tables": parsed["tables"],
        "controls": parsed["controls"],
        "_hrefs": parsed["hrefs"],
        "sha256": parsed["sha256"],
    }


def source_from_link(base, href, local_sources):
    parsed = urlsplit(urljoin(base, href))
    if parsed.scheme not in {"http", "https"} or parsed.netloc.lower() != "taskbarhero.org":
        return None
    path = parsed.path
    if path == "/tr":
        path = "/tr/"
    if not path.startswith("/tr/"):
        return None
    rel = path[4:]
    if rel.endswith("/index.html"):
        rel = rel[:-len("index.html")]
    elif rel == "index.html":
        rel = ""
    if rel:
        local_file = rel if rel.endswith(".html") else rel.rstrip("/") + "/index.html"
    else:
        local_file = "index.html"
    local_id = local_sources.get(local_file)
    if local_id:
        return local_id
    if rel.endswith(".html"):
        return "archive~tr/" + rel
    return "tr~" + (rel.rstrip("/") + "/" if rel else "")


def table_markdown(rows):
    if not rows:
        return "_Tablo satırı yok._"
    width = max(len(row) for row in rows)
    fixed = [list(row) + [""] * (width - len(row)) for row in rows]
    clean = [[cell.replace("|", "\\|").replace("\n", " ") for cell in row] for row in fixed]
    if width == 2 and tuple(clean[0]) not in {("Nadirlik", "Sayı"), ("Ad", "Oran"), ("Sv", "Değer")}:
        clean.insert(0, ["Alan", "Değer"])
    header = clean[0]
    body = clean[1:]
    return "\n".join(["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"] + ["| " + " | ".join(row) + " |" for row in body])


def write_catalog(path, title, records):
    lines = ["# " + title, "", "Yerel Türkçe arşivinden çıkarılmış tablo alanları. Kaynak kimlikleri bağlantı değildir; açıklama metinleri toplu olarak kopyalanmamıştır.", ""]
    for item in records:
        label = item.get("name") or item.get("h1") or item["archive_path"]
        lines.extend(["## " + label, "", "- Kaynak kimliği: " + item["source_id"], "- Arşiv yolu: " + item["archive_path"]])
        for number, rows in enumerate(item.get("tables", []), 1):
            lines.extend(["", "### Tablo " + str(number), "", table_markdown(rows)])
        lines.append("")
    (KB / path).write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def write_json(path, data):
    target = KB / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def tr_source_id(value):
    path = urlsplit(value).path.strip("/")
    if path == "tr":
        route = ""
    elif path.startswith("tr/"):
        route = path[3:]
    else:
        raise ValueError("Türkçe kaynak listesinde beklenmeyen yol")
    return "tr~" + (route.rstrip("/") + "/" if route else "")


def category(rel):
    parts = rel.split("/")
    if parts[0] == "stages":
        return "stages"
    if parts[0] == "monsters":
        return "monsters"
    if parts[0] == "skills" and len(parts) > 2:
        return "skills_" + parts[1]
    if parts[0] == "heroes":
        return "heroes"
    if parts[:2] == ["items", "gear"]:
        return "gear_categories"
    if parts[:2] == ["items", "materials"]:
        return "materials"
    if parts[:2] == ["items", "chests"]:
        return "chests"
    if parts[:2] == ["tools", "drops"]:
        return "drop_tool_snapshots"
    return parts[0]


def name_and_id(record):
    h1 = record["h1"]
    match = re.match(r"\s*(\d{4,6})\s*[·.-]\s*(.*)", h1)
    return (match.group(2).strip(), int(match.group(1))) if match else (h1.strip(), None)


def main():
    if not ARCHIVE.is_dir():
        raise SystemExit("Yerel Türkçe arşiv klasörü bulunamadı: " + str(ARCHIVE))
    known = set(json.loads((LOG / "sitemap_urls.json").read_text(encoding="utf-8")))
    desktop_url_list = WORKSPACE.parents[1] / "TaskbarHero_Turkce_Yollar.txt"
    initial_source_ids_path = LOG / "original_tr_source_ids.txt"
    current_source_ids_path = LOG / "current_tr_source_ids.txt"
    if desktop_url_list.is_file():
        current_ids = {tr_source_id(line.strip()) for line in desktop_url_list.read_text(encoding="utf-8-sig").splitlines() if line.strip()}
        if not initial_source_ids_path.is_file():
            initial_source_ids_path.write_text("\n".join(sorted(current_ids)) + "\n", encoding="utf-8")
        current_source_ids_path.write_text("\n".join(sorted(current_ids)) + "\n", encoding="utf-8")
    elif current_source_ids_path.is_file():
        current_ids = set(current_source_ids_path.read_text(encoding="utf-8").splitlines())
    else:
        raise SystemExit("Türkçe URL listesi veya yerel kaynak kimliği kopyası bulunamadı")
    initial_ids = set(initial_source_ids_path.read_text(encoding="utf-8").splitlines())
    files = sorted(ARCHIVE.rglob("*.html"))
    if not files:
        raise SystemExit("Arşivde HTML sayfası bulunamadı")
    records = [page_record(path, known) for path in files]
    by_path = {record["archive_path"]: record for record in records}
    local_sources = {record["archive_path"]: record["source_id"] for record in records}
    link_edges = set()
    related_by_source = defaultdict(set)
    for record in records:
        base = "https://taskbarhero.org/tr/" + record["archive_path"]
        for href in set(record["_hrefs"]):
            target = source_from_link(base, href, local_sources)
            if target and target != record["source_id"]:
                link_edges.add((record["source_id"], target))
                related_by_source[record["source_id"]].add(target)
    for record in records:
        record.pop("_hrefs")
    by_category = defaultdict(list)
    for record in records:
        by_category[category(record["archive_path"])].append(record)

    for key in ("stages", "monsters", "heroes", "skills_active", "skills_passive", "gear_categories", "materials", "chests"):
        if not by_category[key]:
            raise SystemExit("Beklenen kategori arşivde yok: " + key)

    catalogs = {
        "stages": [r for r in records if category(r["archive_path"]) == "stages" and r["archive_path"].endswith("/index.html") and r["archive_path"] != "stages/index.html"],
        "monsters": [r for r in records if category(r["archive_path"]) == "monsters" and r["archive_path"].endswith("/index.html") and r["archive_path"] != "monsters/index.html"],
        "heroes": [r for r in records if category(r["archive_path"]) == "heroes" and r["archive_path"].endswith("/index.html") and r["archive_path"] != "heroes/index.html"],
        "skills": [r for r in records if category(r["archive_path"]) in {"skills_active", "skills_passive"} and r["archive_path"].endswith("/index.html")],
        "gear": [r for r in records if category(r["archive_path"]) == "gear_categories" and r["archive_path"].endswith("/index.html")],
        "items": [r for r in records if category(r["archive_path"]) in {"materials", "chests"} and r["archive_path"].endswith("/index.html")],
        "runes": [r for r in records if r["archive_path"] == "runes/index.html"],
    }

    for group in catalogs.values():
        for item in group:
            item["name"], item["id"] = name_and_id(item)
    catalogs["stages"].sort(key=lambda x: x["id"] or 0)
    catalogs["monsters"].sort(key=lambda x: x["id"] or 0)
    catalogs["skills"].sort(key=lambda x: x["id"] or 0)
    catalogs["items"].sort(key=lambda x: x["id"] or 0)
    catalogs["heroes"].sort(key=lambda x: x["archive_path"])
    catalogs["gear"].sort(key=lambda x: x["archive_path"])

    write_json("11_Maps/TUM_ASAMALAR_ARSIV.json", {"kaynak": "Yerel Türkçe HTTrack arşivi", "asama_sayisi": len(catalogs["stages"]), "asamalar": catalogs["stages"]})
    write_catalog("11_Maps/TUM_ASAMALAR_ARSIV.md", "Tüm bölüm arşivi", catalogs["stages"])
    write_json("09_Enemies/TUM_CANAVARLAR_ARSIV.json", {"kaynak": "Yerel Türkçe HTTrack arşivi", "canavar_sayisi": len(catalogs["monsters"]), "canavarlar": catalogs["monsters"]})
    write_catalog("09_Enemies/TUM_CANAVARLAR_ARSIV.md", "Tüm canavar ayrıntıları", catalogs["monsters"])
    write_json("04_Skills/TUM_YETENEKLER_ARSIV.json", {"kaynak": "Yerel Türkçe HTTrack arşivi", "yetenek_sayisi": len(catalogs["skills"]), "yetenekler": catalogs["skills"]})
    write_catalog("04_Skills/TUM_YETENEKLER_ARSIV.md", "Tüm yetenek ayrıntıları", catalogs["skills"])
    write_json("02_Heroes/KAHRAMANLAR_ARSIV_VERISI.json", {"kaynak": "Yerel Türkçe HTTrack arşivi", "kahraman_sayisi": len(catalogs["heroes"]), "kahramanlar": catalogs["heroes"]})
    write_catalog("02_Heroes/KAHRAMANLAR_ARSIV_VERISI.md", "Kahraman sayfalarının tabloları", catalogs["heroes"])
    write_json("05_Items/TUM_KATEGORI_ILERLEME_ARSIV.json", {"kaynak": "Yerel Türkçe HTTrack arşivi", "kategori_sayisi": len(catalogs["gear"]), "kategoriler": catalogs["gear"]})
    write_catalog("05_Items/TUM_KATEGORI_ILERLEME_ARSIV.md", "Tüm ekipman kategorilerinin seviye ve nadirlik tabloları", catalogs["gear"])
    rarity_totals = Counter()
    category_totals = []
    base_rows = 0
    for item in catalogs["gear"]:
        rarity_rows = item["tables"][0][1:]
        level_rows = item["tables"][1][1:]
        total = 0
        for rarity, count in rarity_rows:
            value = int(count.replace(",", ""))
            rarity_totals[rarity] += value
            total += value
        base_rows += len(level_rows)
        category_totals.append({"kategori": item["h1"], "varyant_sayimi": total, "adlandirilmis_seviye_satiri": len(level_rows), "source_id": item["source_id"]})
    gear_summary = {"kategori_sayisi": len(category_totals), "adlandirilmis_seviye_satiri": base_rows, "varyant_sayimi": sum(x["varyant_sayimi"] for x in category_totals), "nadirlik_toplamlari": dict(rarity_totals), "kategoriler": category_totals}
    write_json("05_Items/EKIPMAN_NADIRLIK_OZETI.json", gear_summary)
    gear_lines = ["# Ekipman kategorisi ve nadirlik özeti", "", f"20 kategoride {gear_summary['adlandirilmis_seviye_satiri']} adlandırılmış seviye satırı ve nadirlik tablolarından toplanan {gear_summary['varyant_sayimi']} kayıt vardır. Sayım toplamı kategori sayfalarında bildirilen adetleri toplar; arşivde her varyantın ayrı stat satırı yoktur.", "", "| Kategori | Adlandırılmış seviye | Nadirlik kayıt toplamı |", "|---|---:|---:|"]
    gear_lines.extend(f"| {x['kategori']} | {x['adlandirilmis_seviye_satiri']} | {x['varyant_sayimi']} |" for x in category_totals)
    gear_lines.extend(["", "## Nadirlik toplamları", "", "| Nadirlik | Kayıt toplamı |", "|---|---:|"])
    gear_lines.extend(f"| {rarity} | {count} |" for rarity, count in rarity_totals.items())
    (KB / "05_Items" / "EKIPMAN_NADIRLIK_OZETI.md").write_text("\n".join(gear_lines) + "\n", encoding="utf-8")
    write_json("05_Items/TUM_ESYA_AYRINTILARI_ARSIV.json", {"kaynak": "Yerel Türkçe HTTrack arşivi", "ayrinti_sayisi": len(catalogs["items"]), "esya_ayrintilari": catalogs["items"]})
    write_catalog("05_Items/TUM_ESYA_AYRINTILARI_ARSIV.md", "Sandık ve malzeme ayrıntıları", catalogs["items"])
    write_json("07_Runes/RUN_AGACI_ARSIV.json", {"kaynak": "Yerel Türkçe HTTrack arşivi", "sayfalar": catalogs["runes"]})
    write_catalog("07_Runes/RUN_AGACI_ARSIV.md", "Rün ağacı arşiv tablosu", catalogs["runes"])

    drop_records = by_category["drop_tool_snapshots"]
    variants = {}
    for item in drop_records:
        signature = hashlib.sha256(json.dumps(item["tables"], ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()
        variant = variants.setdefault(signature, {"signature": signature, "archive_paths": [], "tables": item["tables"]})
        variant["archive_paths"].append(item["archive_path"])
    drop_data = {"snapshot_sayisi": len(drop_records), "benzersiz_tablo_kumesi": len(variants), "varyantlar": list(variants.values())}
    write_json("18_Rewards/DROP_BULUCU_ARSIV_VARYANTLARI.json", drop_data)

    reviewed_path = LOG / "reviewed_pages.json"
    reviewed = json.loads(reviewed_path.read_text(encoding="utf-8"))
    for item in records:
        if item["source_id"].startswith("tr~"):
            reviewed[item["source_id"]] = item["title"] or item["h1"] or item["archive_path"]
    reviewed_path.write_text(json.dumps(dict(sorted(reviewed.items())), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    manifest_path = KB / "22_Structured_Data" / "ARCHIVE_MANIFEST.csv"
    fields = ["archive_path", "source_id", "title", "h1", "category", "table_count", "table_row_counts", "ui_control_counts", "sha256", "in_sitemap", "related_count", "related_source_ids"]
    with manifest_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for item in records:
            related = sorted(related_by_source.get(item["source_id"], set()))
            writer.writerow({"archive_path": item["archive_path"], "source_id": item["source_id"], "title": item["title"], "h1": item["h1"], "category": category(item["archive_path"]), "table_count": len(item["tables"]), "table_row_counts": ";".join(str(len(t)) for t in item["tables"]), "ui_control_counts": json.dumps(item["controls"], ensure_ascii=False, sort_keys=True, separators=(",", ":")), "sha256": item["sha256"], "in_sitemap": str(item["source_id"] in known).lower(), "related_count": len(related), "related_source_ids": " | ".join(related)})
    links_path = KB / "22_Structured_Data" / "ARCHIVE_LINKS.csv"
    with links_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["source_id", "target_source_id"])
        writer.writerows(sorted(link_edges))

    canonical = [r for r in records if r["source_id"].startswith("tr~")]
    ui_totals = Counter()
    for item in records:
        ui_totals.update(item["controls"])
    ui_counts = dict(sorted(ui_totals.items()))
    ui_data = {"archive_html_pages": len(records), "pages_with_filter_panel": sum(bool(r["controls"].get("data-table-filter")) for r in records), "controls": ui_counts}
    write_json("17_UI_UX/ETKILESIM_VERI.json", ui_data)
    summary = {
        "archive_html_pages": len(records),
        "canonical_turkish_pages": len(canonical),
        "sitemap_matched_pages": sum(r["source_id"] in known for r in canonical),
        "canonical_pages_outside_sitemap": sum(r["source_id"] not in known for r in canonical),
        "provided_turkish_url_count": len(current_ids),
        "provided_turkish_urls_missing_from_archive": len(current_ids - {r["source_id"] for r in canonical}),
        "archive_routes_beyond_provided_list": len({r["source_id"] for r in canonical} - current_ids),
        "initial_turkish_url_count": len(initial_ids),
        "initial_turkish_urls_missing_from_archive": len(initial_ids - {r["source_id"] for r in canonical}),
        "archive_routes_beyond_initial_list": len({r["source_id"] for r in canonical} - initial_ids),
        "query_or_hash_snapshots": len(records) - len(canonical),
        "tool_drop_snapshots": len(drop_records),
        "unique_drop_table_sets": len(variants),
        "internal_link_edges": len(link_edges),
        "internal_link_targets": len({target for _, target in link_edges}),
        "internal_link_targets_without_local_page": len({target for _, target in link_edges} - set(local_sources.values())),
        "catalog_counts": {key: len(value) for key, value in catalogs.items()},
        "equipment_rarity_record_count": gear_summary["varyant_sayimi"],
        "equipment_named_level_rows": gear_summary["adlandirilmis_seviye_satiri"],
        "pages_by_category": dict(sorted(Counter(category(r["archive_path"]) for r in records).items())),
        "table_count": sum(len(r["tables"]) for r in records),
        "table_row_count": sum(len(table) for r in records for table in r["tables"]),
        "ui_pages_with_filter_panel": ui_data["pages_with_filter_panel"],
        "ui_control_counts": ui_counts,
    }
    write_json("22_Structured_Data/ARCHIVE_SUMMARY.json", summary)
    (KB / "00_Index" / "LOCAL_ARCHIVE_IMPORT.md").write_text(
        "# Yerel arşiv aktarımı\n\n"
        + str(summary["archive_html_pages"]) + " HTML dosyası, kullanıcının sağladığı Türkçe arşivden çevrimdışı ayrıştırıldı. "
        + str(summary["canonical_turkish_pages"]) + " sayfanın başlığı ve tabloları kaydedildi; "
        + str(summary["initial_turkish_url_count"]) + " ilk adresin tamamı arşivde bulundu; ilk listede olmayan "
        + str(summary["archive_routes_beyond_initial_list"]) + " rota da arşivden keşfedildi. "
        + "Masaüstü URL listesi " + str(summary["provided_turkish_url_count"]) + " tekil Türkçe rotaya güncellendi. "
        + str(summary["query_or_hash_snapshots"]) + " araç anlık görüntüsü bağlantı olarak değerlendirilmedi.\n\n"
        + str(summary["internal_link_edges"]) + " tekil iç bağlantı eşlemesi ARCHIVE_LINKS.csv içinde. Ayrıntılı kaynak eşlemesi ARCHIVE_MANIFEST.csv dosyasında. "
        + "Her kategori JSON dosyasında tabloların tamamı bulunur. "
        + "Arşiv betiği çevrimiçi istek yapmaz; betik ve yeniden üretim adımları 99_Research_Logs içindedir.\n",
        encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
