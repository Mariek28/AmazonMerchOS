# Ads Workspace

## Purpose
Plan, launch, and optimize Amazon Sponsored Products campaigns.

## Inputs
| Source | File | Why |
|--------|------|-----|
| Ads guardrails | 02_KNOWLEDGE/ADS/ADS_GUARDRAILS.md | Budget limits and math |
| Product card | Product folder/product-card.md | ASIN, price, royalty |
| Business profile | 01_COMMAND_CENTER/BUSINESS_PROFILE.md | Budget constraints |
| Ads launch skill | 05_SKILLS/ads-launch.md | Launch procedure |
| Ads optimization skill | 05_SKILLS/ads-optimization.md | Optimization procedure |

## Process
### For New Campaigns
1. Verify product is uploaded and has an ASIN
2. Calculate break-even and target ACoS using actual royalty
3. Prepare campaign structure using ads-launch skill
4. Present plan — do NOT launch. Wait for human approval.

### For Optimization
1. Owner provides search term report data
2. Analyze using ads-optimization skill
3. Recommend changes — do NOT execute. Wait for human approval.

## Outputs
| Artifact | Location | Format |
|----------|----------|--------|
| Campaign plan | Product folder/ads/ | campaign-plan.md |
| Optimization report | Product folder/ads/ | optimization-YYYY-MM-DD.md |
