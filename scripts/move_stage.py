#!/usr/bin/env python3
"""Move a product to another pipeline stage in the Amazon Merch OS."""

import argparse
import csv
import os
import shutil
from datetime import datetime

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)
PIPELINE = os.path.join(ROOT, "04_PIPELINE")
DATA_DIR = os.path.join(ROOT, "06_DATA")
DESIGNS_CSV = os.path.join(DATA_DIR, "designs.csv")

STAGES = {
    "IDEA": "01_IDEA",
    "RESEARCHED": "02_RESEARCHED",
    "APPROVED": "03_APPROVED",
    "DESIGN_IN_PROGRESS": "04_DESIGN_IN_PROGRESS",
    "COMPLIANCE_REVIEW": "05_COMPLIANCE_REVIEW",
    "METADATA_READY": "06_METADATA_READY",
    "UPLOADED": "07_UPLOADED",
    "ADS_ACTIVE": "08_ADS_ACTIVE",
    "SCALE": "09_SCALE",
    "ARCHIVE": "10_ARCHIVE",
}


def find_product(design_id):
    """Find the current location of a product in the pipeline."""
    for stage_name, stage_folder in STAGES.items():
        stage_path = os.path.join(PIPELINE, stage_folder)
        if not os.path.isdir(stage_path):
            continue
        product_path = os.path.join(stage_path, design_id)
        if os.path.isdir(product_path):
            return stage_name, stage_folder, product_path
    return None, None, None


def update_product_card(card_path, new_stage, approved_by):
    """Update the product card with the new stage and history entry."""
    today = datetime.now().strftime("%Y-%m-%d")

    if not os.path.exists(card_path):
        print(f"  WARNING: Product card not found at {card_path}")
        return

    with open(card_path, "r") as f:
        content = f.read()

    # Update current stage
    lines = content.split("\n")
    updated_lines = []
    for line in lines:
        if line.startswith("- Current Stage:"):
            updated_lines.append(f"- Current Stage: {new_stage}")
        else:
            updated_lines.append(line)

    # Add history entry before the "## Next Action" section
    history_entry = f"| {today} | {new_stage} | Moved | {approved_by} | Stage transition |"
    final_lines = []
    for line in updated_lines:
        if line.startswith("## Next Action"):
            final_lines.append(history_entry)
            final_lines.append("")
        final_lines.append(line)

    with open(card_path, "w") as f:
        f.write("\n".join(final_lines))


def update_designs_csv(design_id, new_stage, approved_by):
    """Update the stage in designs.csv."""
    if not os.path.exists(DESIGNS_CSV):
        print(f"  WARNING: designs.csv not found")
        return

    rows = []
    with open(DESIGNS_CSV, "r", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows.append(header)
        for row in reader:
            if row and row[0] == design_id:
                row[3] = new_stage  # stage column
                if approved_by and not row[6]:
                    row[6] = approved_by  # approved_by column
            rows.append(row)

    with open(DESIGNS_CSV, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)


def move_product(design_id, target_stage, approved_by=""):
    """Move a product folder to the target pipeline stage."""
    target_stage = target_stage.upper()

    if target_stage not in STAGES:
        print(f"\n  ERROR: Unknown stage '{target_stage}'")
        print(f"  Valid stages: {', '.join(STAGES.keys())}")
        return False

    current_stage, current_folder, current_path = find_product(design_id)

    if current_path is None:
        print(f"\n  ERROR: Product '{design_id}' not found in any pipeline stage.")
        return False

    if current_stage == target_stage:
        print(f"\n  Product '{design_id}' is already in stage {target_stage}.")
        return False

    target_folder = STAGES[target_stage]
    target_dir = os.path.join(PIPELINE, target_folder)
    new_path = os.path.join(target_dir, design_id)

    # Move the folder
    os.makedirs(target_dir, exist_ok=True)
    shutil.move(current_path, new_path)

    # Update product card
    card_path = os.path.join(new_path, "product-card.md")
    update_product_card(card_path, target_stage, approved_by)

    # Update designs.csv
    update_designs_csv(design_id, target_stage, approved_by)

    print(f"\n{'=' * 50}")
    print(f"  PRODUCT MOVED")
    print(f"{'=' * 50}")
    print(f"  Design ID:  {design_id}")
    print(f"  From:       {current_folder} ({current_stage})")
    print(f"  To:         {target_folder} ({target_stage})")
    print(f"  Approved:   {approved_by or 'not specified'}")
    print(f"  New path:   04_PIPELINE/{target_folder}/{design_id}/")
    print(f"{'=' * 50}\n")

    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Move a product to another pipeline stage")
    parser.add_argument("design_id", help="Product design ID (e.g., AMZ-20260619-001)")
    parser.add_argument("stage", help="Target stage name (e.g., RESEARCHED)")
    parser.add_argument("--approved-by", default="", help="Who approved this transition")
    args = parser.parse_args()

    move_product(args.design_id, args.stage, args.approved_by)
