import sys

sys.path.insert(0, ".")

from part_a import load_and_clean
from helpers import welch_test, fmt


def build_cuisine_summary(clean):
    by_cuisine = clean.groupby("cuisine")
    cuisine_summary = by_cuisine.agg(
        restaurants=("restaurant_id", "size"),
        total_orders=("monthly_orders", "sum"),
        mean_orders=("monthly_orders", "mean"),
        mean_rating=("rating", "mean"),
    )
    cuisine_summary = cuisine_summary.sort_values("total_orders", ascending=False)
    return cuisine_summary.reset_index()


if __name__ == "__main__":
    clean = load_and_clean()[1]
    print(len(clean))

    cuisine_summary = build_cuisine_summary(clean)
    print(cuisine_summary)
    cuisine_summary.to_csv(
        "outputs/part_b_cuisine_table.csv", index=False, float_format="%.4f"
    )

    by_tier = clean.groupby("price_tier")
    tier_summary = by_tier.agg(
        restaurants=("restaurant_id", "size"),
        total_orders=("monthly_orders", "sum"),
        mean_orders=("monthly_orders", "mean"),
    )
    tier_summary = tier_summary.sort_values("mean_orders", ascending=False)
    tier_summary = tier_summary.reset_index()
    print(tier_summary)
    tier_summary.to_csv(
        "outputs/part_b_tier_table.csv", index=False, float_format="%.4f"
    )

    clean["cell"] = clean["cuisine"] + " | " + clean["price_tier"]
    by_cell = clean.groupby("cell")
    cell_summary = by_cell.agg(
        restaurants=("restaurant_id", "size"),
        mean_orders=("monthly_orders", "mean"),
    )
    cell_summary = cell_summary[cell_summary["restaurants"] >= 10]
    cell_summary = cell_summary.sort_values("mean_orders", ascending=False)
    cell_summary = cell_summary.reset_index()
    print(cell_summary)
    cell_summary.to_csv(
        "outputs/part_b_cell_table.csv", index=False, float_format="%.4f"
    )

    cuisine_by_mean = cuisine_summary.sort_values("mean_orders", ascending=False)
    results = {
        "top_cuisine_by_total_orders": cuisine_summary.iloc[0]["cuisine"],
        "top_cuisine_total_orders": int(cuisine_summary.iloc[0]["total_orders"]),
        "top_cuisine_by_mean_orders": cuisine_by_mean.iloc[0]["cuisine"],
        "top_cuisine_mean_orders": cuisine_by_mean.iloc[0]["mean_orders"],
        "top_price_tier_by_mean_orders": tier_summary.iloc[0]["price_tier"],
        "mean_orders_Budget": tier_summary.loc[
            tier_summary["price_tier"] == "Budget", "mean_orders"
        ].iloc[0],
        "mean_orders_Mid": tier_summary.loc[
            tier_summary["price_tier"] == "Mid", "mean_orders"
        ].iloc[0],
        "mean_orders_Premium": tier_summary.loc[
            tier_summary["price_tier"] == "Premium", "mean_orders"
        ].iloc[0],
        "mean_orders_Luxe": tier_summary.loc[
            tier_summary["price_tier"] == "Luxe", "mean_orders"
        ].iloc[0],
        "cells_with_10_or_more": len(cell_summary),
        "best_cell": cell_summary.iloc[0]["cell"],
        "best_cell_mean_orders": cell_summary.iloc[0]["mean_orders"],
    }

    premium_orders = clean.loc[clean["price_tier"] == "Premium", "monthly_orders"]
    mid_orders = clean.loc[clean["price_tier"] == "Mid", "monthly_orders"]
    test1 = welch_test(premium_orders, mid_orders)
    print(test1)

    pizza_orders = clean.loc[clean["cuisine"] == "Pizza", "monthly_orders"]
    mughlai_orders = clean.loc[clean["cuisine"] == "Mughlai", "monthly_orders"]
    test2 = welch_test(pizza_orders, mughlai_orders)
    print(test2)

    results.update({
        "test1_mean_a": test1[0],
        "test1_mean_b": test1[1],
        "test1_t": test1[2],
        "test1_df": test1[3],
        "test1_p_one_tail": test1[4],
        "test1_reject_h0": "yes" if test1[4] < 0.05 else "no",
        "test2_mean_a": test2[0],
        "test2_mean_b": test2[1],
        "test2_t": test2[2],
        "test2_df": test2[3],
        "test2_p_one_tail": test2[4],
        "test2_reject_h0": "yes" if test2[4] < 0.05 else "no",
    })

    with open("outputs/part_b_results.txt", "w", encoding="utf-8") as output:
        for key, value in results.items():
            output.write(f"{key} = {fmt(value)}\n")