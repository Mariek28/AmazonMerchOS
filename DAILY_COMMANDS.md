# Daily Commands Reference

## Create a new product
```
python3 scripts/new_product.py --niche "Your niche" --concept "Your phrase" --marketplace "US"
```

## Move a product to the next stage
```
python3 scripts/move_stage.py AMZ-XXXXXXXX-NNN STAGE_NAME --approved-by "Your name"
```
Valid stages: IDEA, RESEARCHED, APPROVED, DESIGN_IN_PROGRESS, COMPLIANCE_REVIEW, METADATA_READY, UPLOADED, ADS_ACTIVE, SCALE, ARCHIVE

## Validate the system
```
python3 scripts/validate_system.py
```

## Research a niche
```
Read 03_WORKSPACES/RESEARCH/CONTEXT.md and 05_SKILLS/niche-research.md.
Research this niche: [YOUR TOPIC]. Save to the product folder.
```

## Create design brief
```
Read 03_WORKSPACES/DESIGN/CONTEXT.md and 05_SKILLS/design-brief.md.
Read the approved research for AMZ-XXXXXXXX-NNN.
Create three design concepts. Present all three for my review.
```

## Run compliance review
```
Read 03_WORKSPACES/COMPLIANCE/CONTEXT.md and 05_SKILLS/compliance-review.md.
Review AMZ-XXXXXXXX-NNN. Present risk levels for my review.
```

## Write listing
```
Read 03_WORKSPACES/LISTINGS/CONTEXT.md and 05_SKILLS/listing-metadata.md.
Write the listing for AMZ-XXXXXXXX-NNN. Present for my review.
```

## Prepare ad launch
```
Read 03_WORKSPACES/ADS/CONTEXT.md and 05_SKILLS/ads-launch.md.
Calculate ACoS math for AMZ-XXXXXXXX-NNN. Present campaign plan for my review.
```

## Weekly review
```
Read 05_SKILLS/weekly-review.md and 06_DATA/ files.
Produce the weekly review at 07_OUTPUTS/weekly-review-YYYY-MM-DD.md.
```
