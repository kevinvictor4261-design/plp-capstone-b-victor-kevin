# Data Documentation — PesaPap Capstone (Track B)

## Data Source, Licence & Access Date
- **Source:** Synthetic mobile-money and onboarding experiment dataset generated via `data/generate_capstone_data.py` (extending the PesaPap simulation model across Kenyan counties, channels, and payment products).
- **Licence:** Synthetic educational/portfolio dataset created for the PLP Data Analytics Capstone (`seed = 77`).
- **Date Accessed / Generated:** December 5, 2026 (`seed = 77`, 3,500 users, 14,025 raw transactions, 3,500 experiment assignments).

## Table Grain & Fields Used
- **`users`** (`3,500` rows — grain: **one row per user**):
  - `user_id` (string): Deterministic pseudonymised user identifier (`USR_<12-char SHA-256 prefix>`).
  - `signup_date` (date `YYYY-MM-DD`): Date the user account was created.
  - `county` (string): Standardised Kenyan county (`Nairobi`, `Mombasa`, `Kisumu`, `Nakuru`, `Eldoret`, `Kiambu`, or `Unknown`).
  - `acquisition_channel` (string): Channel through which the user joined (`Organic Search`, `Referral`, `Paid Social`, `Agent Network`, `USSD Promo`).
- **`transactions`** (`14,025` raw rows — grain: **one row per transaction attempt**):
  - `txn_id` (string): Unique transaction identifier (`TXN_<6-digit sequence>`).
  - `user_id` (string): Foreign key referencing `users.user_id`.
  - `txn_date` (date `YYYY-MM-DD`): Date of transaction.
  - `product` (string): Mobile-money product (`Send Money`, `Bill Pay`, `Airtime`, `Merchant Pay`, `Savings Pocket`).
  - `amount` (float): Transaction value in KES.
- **`experiment`** (`3,500` rows — grain: **one row per experimented user**):
  - `user_id` (string): Primary/foreign key referencing `users.user_id`.
  - `group` (string): Onboarding variant (`A` = control, `B` = simplified onboarding).
  - `converted` (int): Binary conversion outcome (`1` = converted, `0` = not converted).

## Ethics and Privacy Statement
- **Personal & Sensitive Fields:** Real-world mobile-money datasets contain personal identifiers (names, phone numbers, national IDs, account numbers) and financial/location histories that are sensitive under data protection principles (including Kenya's Data Protection Act, 2019). This project uses synthetic records and has no real customer PII.
- **Removal & Pseudonymisation:** Raw synthetic user identifiers (`raw_u_XXXXX`) are hashed with a salted SHA-256 digest (`USR_<HEX>`) in `data/generate_capstone_data.py` rather than storing raw identifiers or personal attributes.
- **Non-Identification in Published Outputs:** All charts, SQL summaries, Excel tables, and executive reports present aggregated metrics at the county, acquisition channel, product, cohort, or RFM segment level—never individual user transaction histories.
