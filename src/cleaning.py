import numpy as np
import pandas as pd


def clean_pesapap_data(
    users_df: pd.DataFrame,
    transactions_df: pd.DataFrame,
    experiment_df: pd.DataFrame,
    upper_amount_cap: float = 100000.0,
) -> dict:
    """Clean PesaPap tables and return cleaned DataFrames plus a structured cleaning log."""
    logs = []

    def add_log(table: str, step: str, rows_before: int, rows_after: int, rows_affected: int, notes: str) -> None:
        logs.append({
            "table_name": table,
            "cleaning_step": step,
            "rows_before": int(rows_before),
            "rows_after": int(rows_after),
            "rows_affected": int(rows_affected),
            "notes": notes,
        })

    # --- 1. Clean users ---
    u = users_df.copy()
    before_u = len(u)
    u["user_id"] = u["user_id"].astype(str).str.strip()
    u = u.drop_duplicates(subset=["user_id"], keep="first").reset_index(drop=True)
    add_log("users", "deduplicate_user_id", before_u, len(u), before_u - len(u), "Kept first record per user_id")

    u["signup_dt"] = pd.to_datetime(u["signup_date"], errors="coerce")
    valid_signup_mask = u["signup_dt"].notna()
    dropped_signup = int((~valid_signup_mask).sum())
    u = u[valid_signup_mask].copy()
    u["signup_date"] = u["signup_dt"].dt.strftime("%Y-%m-%d")
    add_log("users", "parse_signup_date", len(u) + dropped_signup, len(u), dropped_signup, "Removed rows with invalid signup_date")

    county_map = {
        "nairobi": "Nairobi",
        "mombasa": "Mombasa",
        "kisumu": "Kisumu",
        "nakuru": "Nakuru",
        "eldoret": "Eldoret",
        "kiambu": "Kiambu",
    }
    raw_county_clean = u["county"].astype("string").str.strip().str.lower()
    missing_counties = int(raw_county_clean.isna().sum() + (raw_county_clean == "").sum())
    u["county"] = raw_county_clean.map(county_map).fillna("Unknown")
    add_log("users", "standardise_county", len(u), len(u), missing_counties, "Trimmed/title-cased counties and filled missing with Unknown")

    channel_map = {
        "organic search": "Organic Search",
        "referral": "Referral",
        "paid social": "Paid Social",
        "agent network": "Agent Network",
        "ussd promo": "USSD Promo",
    }
    raw_channel_clean = u["acquisition_channel"].astype("string").str.strip().str.lower()
    u["acquisition_channel"] = raw_channel_clean.map(channel_map).fillna(
        u["acquisition_channel"].astype("string").str.strip().str.title()
    )
    add_log("users", "standardise_channel", len(u), len(u), len(u), "Standardised acquisition_channel casing and whitespace")

    # --- 2. Clean transactions ---
    t = transactions_df.copy()
    before_t = len(t)
    t["txn_id"] = t["txn_id"].astype(str).str.strip()
    t["user_id"] = t["user_id"].astype(str).str.strip()
    t = t.drop_duplicates(subset=["txn_id"], keep="first").reset_index(drop=True)
    add_log("transactions", "deduplicate_txn_id", before_t, len(t), before_t - len(t), "Removed duplicate txn_id rows")

    before_fk = len(t)
    t = t[t["user_id"].isin(set(u["user_id"]))].copy()
    add_log("transactions", "enforce_user_fk", before_fk, len(t), before_fk - len(t), "Retained only transactions matching a valid user_id")

    t["txn_dt"] = pd.to_datetime(t["txn_date"], errors="coerce")
    t = t.merge(u[["user_id", "signup_dt"]], on="user_id", how="left")

    before_dates = len(t)
    t = t[t["txn_dt"].notna() & (t["txn_dt"] >= t["signup_dt"])].copy()
    add_log("transactions", "filter_post_signup_txns", before_dates, len(t), before_dates - len(t), "Excluded invalid pre-signup transactions (txn_date < signup_date)")

    t["amount"] = pd.to_numeric(t["amount"], errors="coerce")
    before_amt = len(t)
    t = t[t["amount"].notna() & (t["amount"] > 0)].copy()
    add_log("transactions", "filter_positive_amount", before_amt, len(t), before_amt - len(t), "Removed non-positive or non-numeric transaction amounts")

    capped_count = int((t["amount"] > upper_amount_cap).sum())
    t["is_outlier_capped"] = t["amount"] > upper_amount_cap
    t["amount"] = np.minimum(t["amount"], upper_amount_cap).round(2)
    add_log("transactions", "cap_extreme_outliers", len(t), len(t), capped_count, f"Capped amounts above KES {upper_amount_cap:,.0f} and flagged is_outlier_capped")

    t["txn_date"] = t["txn_dt"].dt.strftime("%Y-%m-%d")
    t["product"] = t["product"].astype(str).str.strip().str.title()
    t = t[["txn_id", "user_id", "txn_date", "product", "amount", "is_outlier_capped"]].reset_index(drop=True)

    # --- 3. Clean experiment ---
    e = experiment_df.copy()
    before_e = len(e)
    e["user_id"] = e["user_id"].astype(str).str.strip()
    e["group"] = e["group"].astype(str).str.strip().str.upper()
    e["converted"] = pd.to_numeric(e["converted"], errors="coerce")
    e = e[
        e["user_id"].isin(set(u["user_id"]))
        & e["group"].isin(["A", "B"])
        & e["converted"].isin([0, 1])
    ].drop_duplicates(subset=["user_id"], keep="first")
    e["converted"] = e["converted"].astype(int)
    e = e.reset_index(drop=True)
    add_log("experiment", "validate_experiment_rows", before_e, len(e), before_e - len(e), "Enforced valid user_id, group in {A, B}, and binary converted flag")

    u_clean = u[["user_id", "signup_date", "county", "acquisition_channel"]].reset_index(drop=True)
    cleaning_log = pd.DataFrame(logs)

    return {
        "users": u_clean,
        "transactions": t,
        "experiment": e,
        "cleaning_log": cleaning_log,
    }
