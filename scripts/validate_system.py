#!/usr/bin/env python3
"""Validate the Amazon Merch OS folder structure and files."""

import csv
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)

REQUIRED_DIRS = [
    "01_COMMAND_CENTER",
    "02_KNOWLEDGE/BRAND",
    "02_KNOWLEDGE/PLATFORM",
    "02_KNOWLEDGE/ADS",
    "02_KNOWLEDGE/COMPLIANCE",
    "03_WORKSPACES/RESEARCH",
    "03_WORKSPACES/DESIGN",
    "03_WORKSPACES/COMPLIANCE",
    "03_WORKSPACES/LISTINGS",
    "03_WORKSPACES/ADS",
    "03_WORKSPACES/ANALYTICS",
    "03_WORKSPACES/OPERATIONS",
    "04_PIPELINE/01_IDEA",
    "04_PIPELINE/02_RESEARCHED",
    "04_PIPELINE/03_APPROVED",
    "04_PIPELINE/04_DESIGN_IN_PROGRESS",
    "04_PIPELINE/05_COMPLIANCE_REVIEW",
    "04_PIPELINE/06_METADATA_READY",
    "04_PIPELINE/07_UPLOADED",
    "04_PIPELINE/08_ADS_ACTIVE",
    "04_PIPELINE/09_SCALE",
    "04_PIPELINE/10_ARCHIVE",
    "05_SKILLS",
    "06_DATA",
    "07_OUTPUTS",
    "scripts",
]

REQUIRED_FILES = [
    "CLAUDE.md",
    "AGENTS.md",
    "README.md",
    "DAILY_COMMANDS.md",
    "01_COMMAND_CENTER/BUSINESS_PROFILE.md",
    "01_COMMAND_CENTER/GOALS.md",
    "01_COMMAND_CENTER/SESSION_LOG.md",
    "02_KNOWLEDGE/BRAND/BRAND_VOICE.md",
    "02_KNOWLEDGE/BRAND/DESIGN_STYLE_GUIDE.md",
    "02_KNOWLEDGE/PLATFORM/PLATFORM_RULES.md",
    "02_KNOWLEDGE/ADS/ADS_GUARDRAILS.md",
    "02_KNOWLEDGE/COMPLIANCE/COMPLIANCE_REFERENCE.md",
    "03_WORKSPACES/RESEARCH/CONTEXT.md",
    "03_WORKSPACES/DESIGN/CONTEXT.md",
    "03_WORKSPACES/COMPLIANCE/CONTEXT.md",
    "03_WORKSPACES/LISTINGS/CONTEXT.md",
    "03_WORKSPACES/ADS/CONTEXT.md",
    "03_WORKSPACES/ANALYTICS/CONTEXT.md",
    "03_WORKSPACES/OPERATIONS/CONTEXT.md",
    "04_PIPELINE/PRODUCT_CARD_TEMPLATE.md",
    "05_SKILLS/niche-research.md",
    "05_SKILLS/design-brief.md",
    "05_SKILLS/design-review.md",
    "05_SKILLS/compliance-review.md",
    "05_SKILLS/listing-metadata.md",
    "05_SKILLS/ads-launch.md",
    "05_SKILLS/ads-optimization.md",
    "05_SKILLS/weekly-review.md",
    "06_DATA/designs.csv",
    "06_DATA/niches.csv",
    "06_DATA/performance.csv",
    "06_DATA/campaigns.csv",
    "06_DATA/search_terms.csv",
    "06_DATA/rejections.csv",
    "06_DATA/experiments.csv",
    "scripts/new_product.py",
    "scripts/move_stage.py",
    "scripts/validate_system.py",
]

EXPECTED_CSV_HEADERS = {
    "designs.csv": ["design_id", "niche", "concept", "stage", "marketplace",
                     "created_date", "approved_by", "asin", "price", "royalty", "status"],
    "niches.csv": ["niche_id", "niche_name", "score", "buyer", "occasion",
                    "evergreen_seasonal", "status", "design_count"],
    "performance.csv": ["design_id", "period", "units_sold", "royalty_earned",
                         "ad_spend", "net_profit", "acos", "category"],
    "campaigns.csv": ["campaign_id", "design_id", "campaign_type", "daily_budget",
                       "start_date", "status", "impressions", "clicks", "spend",
                       "orders", "acos"],
    "search_terms.csv": ["design_id", "search_term", "impressions", "clicks",
                          "spend", "orders", "acos", "action", "action_date"],
    "rejections.csv": ["design_id", "rejection_date", "rejection_reason",
                        "phrase_flagged", "corrective_action", "resubmitted"],
    "experiments.csv": ["experiment_id", "design_id", "variable_tested",
                         "control_value", "test_value", "start_date", "end_date",
                         "result", "decision"],
}


def validate():
    """Run all validation checks."""
    errors = []
    warnings = []
    passes = 0

    print("\nAmazon Merch OS Validation")
    print("=" * 40)

    # Check directories
    print("\nChecking directories...")
    for d in REQUIRED_DIRS:
        path = os.path.join(ROOT, d)
        if os.path.isdir(path):
            passes += 1
        else:
            errors.append(f"MISSING DIR: {d}")

    # Check files
    print("Checking files...")
    for f in REQUIRED_FILES:
        path = os.path.join(ROOT, f)
        if os.path.isfile(path):
            passes += 1
        else:
            errors.append(f"MISSING FILE: {f}")

    # Check CSV headers
    print("Checking data files...")
    for csv_name, expected_headers in EXPECTED_CSV_HEADERS.items():
        csv_path = os.path.join(ROOT, "06_DATA", csv_name)
        if os.path.isfile(csv_path):
            with open(csv_path, "r") as f:
                reader = csv.reader(f)
                try:
                    header = next(reader)
                    if header == expected_headers:
                        passes += 1
                    else:
                        errors.append(
                            f"BAD HEADERS in {csv_name}: "
                            f"expected {expected_headers}, got {header}"
                        )
                except StopIteration:
                    errors.append(f"EMPTY FILE: 06_DATA/{csv_name}")

    # Check for duplicate design IDs
    print("Checking for duplicate design IDs...")
    designs_path = os.path.join(ROOT, "06_DATA", "designs.csv")
    if os.path.isfile(designs_path):
        ids = []
        with open(designs_path, "r") as f:
            reader = csv.reader(f)
            next(reader, None)  # skip header
            for row in reader:
                if row:
                    ids.append(row[0])
        dupes = set(x for x in ids if ids.count(x) > 1)
        if dupes:
            errors.append(f"DUPLICATE DESIGN IDS: {dupes}")
        else:
            passes += 1

    # Check product cards in pipeline
    print("Checking pipeline products...")
    pipeline_dir = os.path.join(ROOT, "04_PIPELINE")
    for stage_dir in sorted(os.listdir(pipeline_dir)):
        stage_path = os.path.join(pipeline_dir, stage_dir)
        if not os.path.isdir(stage_path) or not stage_dir[0].isdigit():
            continue
        for product_dir in os.listdir(stage_path):
            product_path = os.path.join(stage_path, product_dir)
            if not os.path.isdir(product_path) or product_dir.startswith("."):
                continue
            card = os.path.join(product_path, "product-card.md")
            if not os.path.isfile(card):
                errors.append(
                    f"MISSING PRODUCT CARD: 04_PIPELINE/{stage_dir}/{product_dir}/product-card.md"
                )
            else:
                passes += 1

    # Check business profile completion
    print("Checking business profile...")
    bp_path = os.path.join(ROOT, "01_COMMAND_CENTER", "BUSINESS_PROFILE.md")
    if os.path.isfile(bp_path):
        with open(bp_path, "r") as f:
            content = f.read()
        empty_fields = content.count(":\n") + content.count(": \n")
        if empty_fields > 5:
            warnings.append(
                f"BUSINESS_PROFILE.md has {empty_fields} empty fields — "
                f"complete before production"
            )

    # Print results
    print("\n" + "=" * 40)
    print("RESULTS")
    print("=" * 40)

    if errors:
        print(f"\n  ERRORS: {len(errors)}")
        for e in errors:
            print(f"    ✗ {e}")

    if warnings:
        print(f"\n  WARNINGS: {len(warnings)}")
        for w in warnings:
            print(f"    ⚠ {w}")

    print(f"\n  PASSED: {passes} checks")

    if not errors:
        print("\n  ✓ PASS — System structure is valid.\n")
        return True
    else:
        print(f"\n  ✗ FAIL — {len(errors)} errors found.\n")
        return False


if __name__ == "__main__":
    success = validate()
    sys.exit(0 if success else 1)
