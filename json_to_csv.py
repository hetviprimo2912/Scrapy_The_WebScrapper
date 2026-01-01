import json
import csv

INPUT_FILE = "primocys.json"
OUTPUT_FILE = "primocys.csv"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)

    writer.writerow([
        "page_url",
        "status",
        "title",
        "h1",
        "h2",
        "h3",
        "paragraphs",
        "links",
        "images"
    ])

    for item in data:
        writer.writerow([
            item.get("page_url"),
            item.get("status"),
            item.get("title"),
            " | ".join(item.get("headings", {}).get("h1", [])),
            " | ".join(item.get("headings", {}).get("h2", [])),
            " | ".join(item.get("headings", {}).get("h3", [])),
            " | ".join(item.get("paragraphs", [])),
            " | ".join(item.get("links", [])),
            " | ".join(item.get("images", [])),
        ])
