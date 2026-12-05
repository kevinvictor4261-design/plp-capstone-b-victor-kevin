import hashlib
import os
import numpy as np
import pandas as pd


def pseudonymise_id(raw_id: str, salt: str = "pesapap_capstone_2026") -> str:
    digest = hashlib.sha256(f"{salt}:{raw_id}".encode("utf-8")).hexdigest()[:12].upper()
    return f"USR_{digest}"


def generate_data(seed: int = 77, n_users: int = 3500, n_txns: int = 14000, output_dir: str = "data") -> dict:
    rng = np.random.default_rng(seed)
    os.makedirs(output_dir, exist_ok=True)

    counties = ["Nairobi", "Mombasa", "Kisumu", "Nakuru", "Eldoret", "Kiambu"]
    county_probs = [0.34, 0.16, 0.14, 0.13, 0.12, 0.11]

    channels = ["Organic Search", "Referral", "Paid Social", "Agent Network", "USSD Promo"]
    channel_probs = [0.27, 0.22, 0.21, 0.18, 0.12]

    products = ["Send Money", "Bill Pay", "Airtime", "Merchant Pay", "Savings Pocket"]
    product_probs = [0.34, 0.22, 0.18, 0.16, 0.10]

    signup_start = pd.Timestamp("2026-01-01")
    signup_days = int((pd.Timestamp("2026-05-15") - signup_start).days)

    raw_user_ids = [f"raw_u_{i:05d}" for i in range(1, n_users + 1)]
    user_ids = [pseudonymise_id(uid) for uid in raw_user_ids]

    signup_dates = [
        (signup_start + pd.Timedelta(days=int(d))).strftime("%Y-%m-%d")
        for d in rng.integers(0, signup_days + 1, size=n_users)
    ]

    users_df = pd.DataFrame({
        "user_id": user_ids,
        "signup_date": signup_dates,
        "county": rng.choice(counties, size=n_users, p=county_probs),
        "acquisition_channel": rng.choice(channels, size=n_users, p=channel_probs),
    })

    # Inject subtle casing/whitespace & missing county issues for cleaning audit
    dirty_idx = rng.choice(n_users, size=45, replace=False)
    for idx in dirty_idx[:15]:
        users_df.loc[idx, "county"] = f"  {users_df.loc[idx, 'county'].lower()}  "
    for idx in dirty_idx[15:30]:
        users_df.loc[idx, "acquisition_channel"] = users_df.loc[idx, "acquisition_channel"].upper()
    for idx in dirty_idx[30:]:
        users_df.loc[idx, "county"] = None

    # Transactions table (14,000 rows, including intentional anomalies)
    txn_start = pd.Timestamp("2026-01-05")
    txn_days = int((pd.Timestamp("2026-06-30") - txn_start).days)

    sampled_users = rng.choice(user_ids, size=n_txns, replace=True)
    txn_dates = [
        (txn_start + pd.Timedelta(days=int(d))).strftime("%Y-%m-%d")
        for d in rng.integers(0, txn_days + 1, size=n_txns)
    ]
    txn_products = rng.choice(products, size=n_txns, p=product_probs)

    base_amounts = rng.lognormal(mean=6.4, sigma=0.75, size=n_txns).round(2)
    amounts = np.clip(base_amounts, 20.0, 25000.0)

    # Inject extreme outlier amounts & negative amounts
    outlier_idx = rng.choice(n_txns, size=20, replace=False)
    amounts[outlier_idx[:10]] = 950000.0
    amounts[outlier_idx[10:15]] = -150.0

    txn_ids = [f"TXN_{i:06d}" for i in range(1, n_txns + 1)]
    transactions_df = pd.DataFrame({
        "txn_id": txn_ids,
        "user_id": sampled_users,
        "txn_date": txn_dates,
        "product": txn_products,
        "amount": amounts,
    })

    # Append 25 exact duplicate transaction rows
    dup_rows = transactions_df.iloc[:25].copy()
    transactions_df = pd.concat([transactions_df, dup_rows], ignore_index=True)

    # Experiment table (3,500 rows, 1:1 with users)
    groups = rng.choice(["A", "B"], size=n_users, p=[0.5, 0.5])
    channel_boost = np.where(users_df["acquisition_channel"].str.contains("REFERRAL", case=False, na=False), 0.03, 0.0)
    group_boost = np.where(groups == "B", 0.045, 0.0)
    conv_probs = np.clip(0.14 + group_boost + channel_boost, 0.05, 0.60)
    converted = rng.binomial(1, conv_probs, size=n_users)

    experiment_df = pd.DataFrame({
        "user_id": user_ids,
        "group": groups,
        "converted": converted,
    })

    users_path = os.path.join(output_dir, "users.csv")
    txns_path = os.path.join(output_dir, "transactions.csv")
    exp_path = os.path.join(output_dir, "experiment.csv")

    users_df.to_csv(users_path, index=False)
    transactions_df.to_csv(txns_path, index=False)
    experiment_df.to_csv(exp_path, index=False)

    return {
        "users": users_df,
        "transactions": transactions_df,
        "experiment": experiment_df,
    }


if __name__ == "__main__":
    tables = generate_data()
    for name, df in tables.items():
        print(f"{name}: {df.shape[0]} rows, {df.shape[1]} columns")
