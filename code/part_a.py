import sys
sys.path.insert(0, ".")

from pathlib import Path

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


TIER1_CITIES = [
    "Mumbai", "Delhi", "Bengaluru", "Hyderabad",
    "Chennai", "Kolkata", "Pune", "Ahmedabad",
]


def standardize_city(value):
    city = value.strip().lower()
    synonyms = {
        "bangalore": "Bengaluru",
        "new delhi": "Delhi",
        "bombay": "Mumbai",
        "calcutta": "Kolkata",
        "madras": "Chennai",
    }
    return synonyms.get(city, city.title())


def standardize_cuisine(value):
    cuisine = value.strip().lower().replace("-", " ")
    if cuisine == "fastfood":
        cuisine = "fast food"
    return cuisine.title()


def standardize_chain(value):
    return 1 if value.strip().lower() in ("yes", "y") else 0


def label_price_tier(price):
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"


def load_and_clean():
    raw = load_csv("data/restaurants_raw.csv")
    # 1. Count and drop exact duplicates.
    duplicate_rows = int(raw.duplicated(keep="first").sum())
    deduped = drop_exact_duplicates(raw)

    # 2. Count defects before changing any values.
    blank_rating = int(deduped["rating"].isna().sum())
    impossible_rating = int((deduped["rating"] > 5).sum())
    impossible_price = int((deduped["price_for_two"] > 3000).sum())
    negative_orders = int((deduped["monthly_orders"] < 0).sum())
    city_spellings = count_distinct(deduped["city"])
    cuisine_spellings = count_distinct(deduped["cuisine"])
    chain_variants = int((~deduped["is_chain"].isin(["Yes", "No"])).sum())

    # 3. Standardise text.
    cleaned = deduped.copy()
    cleaned["city"] = cleaned["city"].map(standardize_city)
    cleaned["cuisine"] = cleaned["cuisine"].map(standardize_cuisine)
    cleaned["is_chain"] = cleaned["is_chain"].map(standardize_chain)
    cities_after = count_distinct(cleaned["city"])
    cuisines_after = count_distinct(cleaned["cuisine"])

    # 4. Calculate valid medians before replacing impossible values.
    median_valid_rating = cleaned.loc[cleaned["rating"] <= 5, "rating"].median()
    median_valid_price = cleaned.loc[cleaned["price_for_two"] <= 3000, "price_for_two"].median()
    median_valid_orders = cleaned.loc[cleaned["monthly_orders"] >= 0, "monthly_orders"].median()

    cleaned.loc[cleaned["rating"] > 5, "rating"] = median_valid_rating
    cleaned.loc[cleaned["price_for_two"] > 3000, "price_for_two"] = median_valid_price
    cleaned.loc[cleaned["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

    # 5. Fill blank ratings with the mean after Step 4.
    mean_rating_observed = cleaned["rating"].mean()
    cleaned["rating"] = cleaned["rating"].fillna(mean_rating_observed)

    # 6. Keep only Tier-1 cities.
    tier1 = cleaned.loc[cleaned["city"].isin(TIER1_CITIES)].copy()

    # 7. Assign price tiers.
    tier1["price_tier"] = tier1["price_for_two"].map(label_price_tier)

    results = {
        "raw_rows": len(raw),
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": len(deduped),
        "blank_rating": blank_rating,
        "impossible_rating": impossible_rating,
        "impossible_price": impossible_price,
        "negative_orders": negative_orders,
        "distinct_city_spellings_before": city_spellings,
        "distinct_cuisine_spellings_before": cuisine_spellings,
        "distinct_city_after": cities_after,
        "distinct_cuisine_after": cuisines_after,
        "median_valid_rating": median_valid_rating,
        "median_valid_price": median_valid_price,
        "median_valid_orders": median_valid_orders,
        "mean_rating_observed": mean_rating_observed,
        "tier1_rows": len(tier1),
        "tier2_rows_excluded": len(cleaned) - len(tier1),
        "chain_restaurants": int(tier1["is_chain"].sum()),
        "tier_Budget": int((tier1["price_tier"] == "Budget").sum()),
        "tier_Mid": int((tier1["price_tier"] == "Mid").sum()),
        "tier_Premium": int((tier1["price_tier"] == "Premium").sum()),
        "tier_Luxe": int((tier1["price_tier"] == "Luxe").sum()),
        "total_monthly_orders": int(tier1["monthly_orders"].sum()),
        "mean_monthly_orders": tier1["monthly_orders"].mean(),
        "mean_rating_clean": tier1["rating"].mean(),
    }
    return raw, tier1, results, chain_variants


def main():
    raw, _, results, chain_variants = load_and_clean()
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    with (output_dir / "fingerprint.txt").open("w", encoding="utf-8") as file:
        file.write(f"restaurants_raw.csv rows = {len(raw)}\n")
        file.write(f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}\n")
        file.write(f"sum of price_for_two = {int(raw['price_for_two'].sum())}\n")

    with (output_dir / "part_a_results.txt").open("w", encoding="utf-8") as file:
        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    print("Wrote outputs/fingerprint.txt and outputs/part_a_results.txt")
    print("Nonstandard is_chain values:", chain_variants)


if __name__ == "__main__":
    main()