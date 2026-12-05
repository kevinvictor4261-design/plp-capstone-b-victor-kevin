# Executive Summary — PesaPap Growth & Onboarding Experiment (Track B)

## Big Idea
Streamlining PesaPap's onboarding experience (`Group B`) and focusing activation prompts on high-volume counties and repeat-payment products can lift new-user conversion and transaction volume without sacrificing data integrity.

## Key Findings
- **Core Funnel & Volume:** Out of **3,500** registered users, **3,117** (**89.06%**) completed at least one valid transaction, generating **KES 7,784,213.36** across **9,009** valid transactions (**KES 864.05** average transaction size; **KES 2,224.06** ARPU).
- **Channel & Product Concentration:** Transaction volume concentrates around core payment products (`Send Money`, `Bill Pay`, `Airtime`, `Merchant Pay`, `Savings Pocket`) and top counties (`Nairobi`, `Mombasa`, `Kisumu`, `Nakuru`, `Eldoret`, `Kiambu`), while inactive and one-time users represent a clear activation opportunity.
- **Onboarding A/B Test:** Group B converted at **18.39%** (`327/1778`) versus **13.65%** (`235/1722`) in Group A—an absolute lift of **+4.74 percentage points** (**+34.77%** relative lift, **95% CI: [+2.32%, +7.17%]**, $\chi^2 = 14.6094$, **$p = 0.0001$**).

## Recommendations
1. **Roll Out Group B Onboarding:** Ship the simplified onboarding flow to 100% of new signups if statistically significant at $\alpha = 0.05$; otherwise run a longer power-checked test before full rollout.
2. **Target Dormant & Low-Frequency Users:** Trigger first-transaction incentives (`Airtime` or `Bill Pay` prompts) within 7 days of signup for unactivated users.
3. **Reinforce High-Volume Channels & Counties:** Align agent and referral onboarding support with top-performing counties and acquisition channels while monitoring cohort retention.

## Business Impact
Scaling a **+4.74 percentage-point** conversion gain across every **3,500** new signups adds approximately **166** converted users per cohort cycle, creating measurable upside in active accounts and gross transaction volume when paired with post-activation retention.

## Limitations
- **Synthetic Simulation:** Data is synthetically generated (`seed = 77`) and may not capture live network outages, fee changes, or seasonal shocks.
- **Right-Censored Cohorts:** Later monthly signup cohorts have fewer observed months, making later retention periods partial.
- **Conversion vs. Downstream LTV:** `converted` measures initial experiment conversion rather than multi-month net fee margin or churn after conversion.
