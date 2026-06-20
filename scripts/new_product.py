#!/usr/bin/env python3
"""Create a new product in the Amazon Merch OS pipeline."""

import argparse
import csv
import os
import shutil
from datetime import datetime

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)
PIPELINE = os.path.join(ROOT, "04_PIPELINE")
IDEA_DIR = os.path.join(PIPELINE, "01_IDEA")
DATA_DIR = os.path.join(ROOT, "06_DATA")
DESIGNS_CSV = os.path.join(DATA_DIR, "designs.csv")
TEMPLATE = os.path.join(PIPELINE, "PRODUCT_CARD_TEMPLATE.md")


def get_next_id():
    """Generate the next product ID: AMZ-YYYYMMDD-NNN."""
    today = datetime.now().strftime("%Y%m%d")
    prefix = f"AMZ-{today}-"

    existing = []
    for stage_dir in os.listdir(PIPELINE):
        stage_path = os.path.join(PIPELINE, stage_dir)
        if not os.path.isdir(stage_path) or stage_dir.startswith("."):
            continue
        for item in os.listdir(stage_path):
            if item.startswith(prefix):
                try:
                    num = int(item.split("-")[-1])
                    existing.append(num)
                except ValueError:
                    pass

    next_num = max(existing, default=0) + 1
    return f"{prefix}{next_num:03d}"


def create_product(niche, concept, marketplace="US"):
    """Create a new product folder with all required subfolders and files."""
    design_id = get_next_id()
    today = datetime.now().strftime("%Y-%m-%d")

    # Create product folder in 01_IDEA
    product_dir = os.path.join(IDEA_DIR, design_id)
    subdirs = ["research", "design", "compliance", "listing", "ads", "performance"]
    for sub in subdirs:
        os.makedirs(os.path.join(product_dir, sub), exist_ok=True)

    # Create product card from template
    if os.path.exists(TEMPLATE):
        with open(TEMPLATE, "r") as f:
            card = f.read()
    else:
        card = f"# Product Card: {design_id}\n\n"

    card = card.replace("{{DESIGN_ID}}", design_id)
    card = card.replace("{{DATE}}", today)
    card = card.replace("{{NICHE}}", niche)
    card = card.replace("{{CONCEPT}}", concept)
    card = card.replace("{{MARKETPLACE}}", marketplace)

    card_path = os.path.join(product_dir, "product-card.md")
    with open(card_path, "w") as f:
        f.write(card)

    # Create niche scorecard placeholder
    scorecard_path = os.path.join(product_dir, "research", "niche-scorecard.md")
    with open(scorecard_path, "w") as f:
        f.write(f"# Niche Scorecard: {design_id}\n\n")
        f.write(f"- Niche: {niche}\n")
        f.write(f"- Concept: {concept}\n")
        f.write(f"- Marketplace: {marketplace}\n")
        f.write(f"- Status: PENDING RESEARCH\n")

    # Add to designs.csv
    row = [design_id, niche, concept, "IDEA", marketplace, today, "", "", "", "", "active"]
    if os.path.exists(DESIGNS_CSV):
        with open(DESIGNS_CSV, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(row)
    else:
        with open(DESIGNS_CSV, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "design_id", "niche", "concept", "stage", "marketplace",
                "created_date", "approved_by", "asin", "price", "royalty", "status"
            ])
            writer.writerow(row)

    print(f"\n{'=' * 50}")
    print(f"  NEW PRODUCT CREATED")
    print(f"{'=' * 50}")
    print(f"  Design ID:   {design_id}")
    print(f"  Niche:       {niche}")
    print(f"  Concept:     {concept}")
    print(f"  Marketplace: {marketplace}")
    print(f"  Stage:       01_IDEA")
    print(f"  Folder:      04_PIPELINE/01_IDEA/{design_id}/")
    print(f"  Card:        04_PIPELINE/01_IDEA/{design_id}/product-card.md")
    print(f"{'=' * 50}")
    print(f"\n  Next step: Run niche research using the RESEARCH workspace.\n")

    return design_id


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create a new Amazon Merch product")
    parser.add_argument("--niche", required=True, help="Niche description")
    parser.add_argument("--concept", required=True, help="Phrase or visual concept")
    parser.add_argument("--marketplace", default="US", help="Marketplace (default: US)")
    args = parser.parse_args()

    create_product(args.niche, args.concept, args.marketplace)
