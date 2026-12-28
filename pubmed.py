"""PaperDNA · PubMed candidate retrieval and offline citation review (Python 3.9+)."""
import argparse
import json
import re
import sys
import time
import unicodedata
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import datetime, timezone
from http.client import HTTPException
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen


def keys(row):
    def norm(field):
        text = unicodedata.normalize("NFKC", str(row.get(field) or "")).casefold()
        return " ".join(text.split())

    doi = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", norm("doi"))
    pmid = re.sub(r"^pmid:\s*", "", norm("pmid"))
    return {"doi": doi if re.fullmatch(r"10\.\d{4,9}/\S+", doi) else "",
            "pmid": pmid if re.fullmatch(r"[1-9][0-9]*", pmid) else "",
            "title": norm("title").rstrip(".。")}


def review(rows):
    """1-based row groups. Never merge overlapping groups transitively."""
    if not isinstance(rows, list):
        raise ValueError("Expected a JSON array of citation objects.")
    index = defaultdict(list)
    normalized = {}
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict) or any(
            row.get(k) is not None and not (isinstance(row[k], str) or
                                            (k in ("pmid", "year") and type(row[k]) is int))
            for k in ("title", "pmid", "doi", "year", "abstract")
        ):
            raise ValueError(f"Invalid citation at row {i}.")
        normalized[i] = keys(row)
        if not any(normalized[i].values()):
            raise ValueError(f"Row {i} needs a title, PMID or DOI.")
        for field, value in normalized[i].items():
            if value:
                index[field, value].append(i)
    groups = defaultdict(list)
    for (field, _), ids in index.items():
        if len(ids) > 1:
            groups[tuple(ids)].append(field)
    results = []
    for ids, fields in groups.items():
        conflicts = [k for k in ("doi", "pmid", "title")
                     if len({normalized[i][k] for i in ids} - {""}) > 1]
        if len({str(rows[i-1].get("year") or "").strip() for i in ids} - {""}) > 1:
            conflicts.append("year")
        results.append({"rows": ids, "matched": fields, "conflicts": conflicts,
                        "status": "conflict" if conflicts else "possible_duplicate"})
    return results


def request(endpoint, **params):
    base = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
    args = urlencode(dict(params, db="pubmed", tool="paperdna"))
    with urlopen(base + endpoint + ".fcgi?" + args, timeout=30) as response:
        return response.read()


def citation(node):
    def text(element):
        return "" if element is None else " ".join("".join(element.itertext()).split())

    book = node.tag == "PubmedBookArticle"
    root = node.find("BookDocument" if book else "MedlineCitation")
    article = root if book else root.find("Article")
    date = article.find("Book/PubDate" if book else "Journal/JournalIssue/PubDate")
    year = re.search(r"\b[12]\d{3}\b", " ".join(date.itertext()) if date is not None else "")
    abstract = []
    for block in article.findall("Abstract/AbstractText"):
        label = block.get("Label")
        abstract.append((label + ": " if label else "") + text(block))
    doi = text(node.find(".//ArticleIdList/ArticleId[@IdType='doi']"))
    return {"pmid": text(root.find("PMID")),
            "doi": doi or text(article.find("ELocationID[@EIdType='doi']")),
            "title": text(article.find("ArticleTitle")) or text(article.find("Book/BookTitle")),
            "year": year.group() if year else text(article.find("ArticleDate/Year")),
            "abstract": "\n".join(abstract)}


def search(query, limit, report):
    if not query.strip() or not 1 <= limit <= 100:
        raise ValueError("Supply nonempty public keywords and --limit 1..100.")
    report["date_utc"] = datetime.now(timezone.utc).date().isoformat()
    result = json.loads(request("esearch", term=query, retmode="json", sort="relevance",
                                retmax=limit))["esearchresult"]
    if result.get("error") or result.get("errorlist"):
        raise ValueError(str(result.get("error") or result["errorlist"]))
    ids = result["idlist"]
    total = int(result["count"])
    if len(set(ids)) != len(ids) or len(ids) != min(limit, total):
        raise ValueError("Incomplete or inconsistent PubMed ID list.")
    report.update(total=total, translated_query=result.get("querytranslation"),
                  warnings=result.get("warninglist", {}), truncated=total > len(ids))
    if not ids:
        return []
    time.sleep(0.4)
    root = ET.fromstring(request("efetch", id=",".join(ids), retmode="xml"))
    found = {}
    for node in root:
        if node.tag in ("PubmedArticle", "PubmedBookArticle"):
            row = citation(node)
            found[row["pmid"]] = row
    if set(ids) != set(found):
        raise ValueError(f"PubMed returned {len(found)} records for {len(ids)} requested IDs. Check response.")
    return [found[i] for i in ids]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--query", help="Send only authorized public search terms to PubMed.")
    mode.add_argument("--input", type=Path, help="Offline UTF-8 JSON array. Never uploaded.")
    parser.add_argument("--limit", default=10, type=int, help="PubMed sample size (1..100).")
    args = parser.parse_args()
    report = dict(status="error", source="offline" if args.input else "PubMed",
                  date_utc=None, query=args.query, total=None, retrieved=0, truncated=None)
    try:
        if args.input:
            rows = json.loads(args.input.read_text(encoding="utf-8-sig"))
        else:
            rows = search(args.query, args.limit, report)
        groups = review(rows)
        report.update(status="ok", records=rows, duplicate_groups=groups, retrieved=len(rows))
    except (OSError, HTTPException, ValueError, KeyError, TypeError, AttributeError, ET.ParseError) as error:
        report["error"] = f"{type(error).__name__}: {error}"
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(report["status"] != "ok")


if __name__ == "__main__":
    sys.exit(main())
