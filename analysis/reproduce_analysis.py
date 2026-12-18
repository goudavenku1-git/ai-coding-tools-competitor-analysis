"""Verify the published summary using only Python's standard library."""
from collections import Counter
from pathlib import Path
import csv

DATA = Path(__file__).resolve().parents[1] / "data"


def read(name):
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


reviews = read("customer_reviews.csv")
counts = Counter(row["Primary theme"] for row in reviews)
products = Counter(row["Product"] for row in reviews)
assert len({row["ID"] for row in reviews}) == len(reviews), "Duplicate review ID"
assert len({(row['Product'], row['Date / review locator'], row['Source URL']) for row in reviews}) == len(reviews), "Duplicate locators"
assert len(products) == 6, "Unexpected competitor count"
assert len(read("competitor_matrix.csv")) == 20, "Unexpected criteria count"
for row in read("pain_points.csv"):
    assert counts[row["Theme"]] == int(row["Review count"])
    expected_share = counts[row["Theme"]] / len(reviews)
    assert abs(expected_share - float(row["Share of all reviews"])) < 0.000001

opportunities = read("ranked_product_opportunities.csv")
for row in opportunities:
    count = counts[row["Theme mapped"]]
    assert count == int(row["Supporting reviews"])
    rank = 1 + sum(counts[r["Theme mapped"]] > count for r in opportunities)
    assert rank == int(row["Rank"])

print(f"{len(reviews)} unique records; {len(products)} products")
print("Primary themes (counts and shares of all reviews):")
for theme, count in counts.most_common():
    print(f"  {theme:27} {count:3} ({count / len(reviews):.1%})")
print("Five ranked opportunities:")
for row in opportunities:
    print(f"  {row['Rank']}. {row['Opportunity']} ({row['Supporting reviews']})")
print("All numerical checks passed.")
