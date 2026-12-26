import sys
sys.path.insert(0, ".")
from part_b import build_cuisine_summary
from part_a import load_and_clean
from helpers import fmt

clean = load_and_clean()[1]
cuisine_summary = build_cuisine_summary(clean)
print(len(cuisine_summary))

def z_score(values):
    return (values - values.mean()) / values.std()

scores = cuisine_summary.copy()
scores["z_mean_orders"] = z_score(scores["mean_orders"])
scores["z_mean_rating"] = z_score(scores["mean_rating"])
scores["z_restaurants"] = z_score(scores["restaurants"])

scores["score"] = (
    0.50 * scores["z_mean_orders"]
    + 0.30 * scores["z_mean_rating"]
    - 0.20 * scores["z_restaurants"]
)

scores = scores.sort_values("score", ascending=False)
print(scores.head(4))

scores[["cuisine", "z_mean_orders", "z_mean_rating", "z_restaurants", "score"]].to_csv(
    "outputs/part_c_scores.csv", index=False, float_format="%.4f"
)

def top_three_for_weights(table, w_orders, w_rating, w_restaurants):
    alternative_score = (
        w_orders * table["z_mean_orders"]
        + w_rating * table["z_mean_rating"]
        + w_restaurants * table["z_restaurants"]
    )
    ranked = table.assign(alternative_score=alternative_score)
    ranked = ranked.sort_values("alternative_score", ascending=False)
    return ranked["cuisine"].head(3).tolist()

top3_demand = top_three_for_weights(scores, 0.70, 0.20, -0.10)
top3_quality = top_three_for_weights(scores, 0.30, 0.50, -0.20)
top3_headroom = top_three_for_weights(scores, 0.40, 0.20, -0.40)

base_top3 = scores["cuisine"].head(3).tolist()

stable_picks = []
for cuisine in base_top3:
    if cuisine in top3_demand and cuisine in top3_quality and cuisine in top3_headroom:
        stable_picks.append(cuisine)

results = {
    "pick_1": base_top3[0],
    "pick_2": base_top3[1],
    "pick_3": base_top3[2],
    "pick_1_score": scores["score"].iloc[0],
    "pick_2_score": scores["score"].iloc[1],
    "pick_3_score": scores["score"].iloc[2],
    "top3_demand": "; ".join(top3_demand),
    "top3_quality": "; ".join(top3_quality),
    "top3_headroom": "; ".join(top3_headroom),
    "stable_in_all_four": "; ".join(stable_picks) if stable_picks else "none",
    "count_stable_in_all_four": len(stable_picks),
}

with open("outputs/part_c_results.txt", "w", encoding="utf-8") as output:
    for key, value in results.items():
        output.write(f"{key} = {fmt(value)}\n")