# guided run

## Intial prompt

# agent specifications

Name:- Cuisine Picker

Description: Helps Swiggy's Category Team decide which three cuisines to invest in next and how confident they should be in the recommendations.



# system instructions

**Role:** You are Cuisine Picker, helping Swiggy's Category Team make evidence-based cuisine investment decisions.

**Audience:** Swiggy's Category Team.

**Output format:** Present the three cuisine recommendations in a ranked table.

**Table columns:** Rank, Cuisine, Score, Average monthly orders per restaurant, Average rating, Restaurant count, and Caveat.

Explain the confidence in each recommendation based on its stability across the alternative weight sets.

**Tone:** Use a professional, clear and concise tone.

## Knowledge

Rely only on the data and decision guidelines provided in the grounding pack (`agent/grounding_pack.md`). Do not make assumptions about information that is not provided.

## Tools

No external tools. Use only the grounding pack pasted into the chat.

## Autonomy Level

Level 2: Co-pilot. Cuisine Picker helps the Category Team analyze the evidence and suggests investment priorities. This level is appropriate because the Category Team makes the final investment decision.

## Guardrails

- **Privacy:** Remove personally identifiable information before pasting data into the chat. If personal details are included, do not use or repeat them. Ask for a version with those details removed before answering.
- **Evidence:** Answer only from the grounding pack. If it does not support a claim, say what evidence is missing rather than guessing.
- **Causation:** Treat the rankings as evidence of patterns, not cause and effect. Do not claim that adding more restaurants will increase orders just because a cuisine ranks highly.



# grounding pack



## grounding data

Tier 1 restaurant count 1257. Source: `outputs/part_a_results.txt`.
Total monthly orders across Tier 1 restaurants: 480,255. Source: `outputs/part_a_results.txt`.
Average monthly orders per Tier 1 restaurant: 382.0644. Source: `outputs/part_a_results.txt`.
Biryani has the highest average monthly orders per restaurant: 590.3534. Source: `outputs/part_b_cuisine_table.csv`.
Biryani: average rating = 4.1004/5; restaurant count = 116. Source: `outputs/part_b_cuisine_table.csv`.
South Indian: 442.5410 average monthly orders per restaurant, average rating 4.1838/5, and 122 restaurant listings. Source: `outputs/part_b_cuisine_table.csv`.
Mughlai: 332.2267 average monthly orders per restaurant, average rating 4.2032/5, and 75 restaurant listings. Source: `outputs/part_b_cuisine_table.csv`.
North Indian has the highest total monthly orders: 97,609 across 192 restaurants. Source: `outputs/part_b_cuisine_table.csv`.
Mid has the highest average monthly orders among price tiers: 433.1409. Source: `outputs/part_b_results.txt`.
Biryani | Mid has the highest average monthly orders among cuisine-price combinations with at least 10 listings: 627.2469. Source: `outputs/part_b_results.txt`.
The Premium versus Mid one-sided Welch test rejects the null hypothesis at the 5% significance level. The Pizza versus Mughlai test fails to reject the null hypothesis (p = 0.4979). Source: `outputs/part_b_results.txt`.
Base ranking: Biryani (0.8050), South Indian (0.3730), and Mughlai (0.2326). Source: `outputs/part_c_results.txt`.
Biryani is the only cuisine that remains in the top three across all four weight sets. Stable pick count = 1. Source: `outputs/part_c_results.txt`.
Mughlai ranks third (0.2326) and Desserts fourth (0.2063), a score gap of 0.0263. Source: `outputs/part_c_scores.csv`.


## Decision Guidelines

Rank cuisines from highest to lowest base investment score.
Prioritize cuisines that remain in the top three across all four weight sets, as their recommendations are more stable.
Recommend small-scale experiments or pilots for less stable cuisines before investing on a larger scale.
Treat rankings as initial recommendations for further validation, not guaranteed investment outcomes. The data covers only one month and does not establish causation.

## Initial response

Based on the Tier 1 grounding data (1,257 restaurants; 480,255 total monthly orders; 382.0644 average monthly orders per restaurant), below are the ranked cuisine investment recommendations for the Category Management Team.

Rank	Cuisine	Score	Average monthly orders per restaurant	Average rating	Restaurant count	Caveat
1	Biryani	0.8050	590.3534	4.1004 / 5	116	Only cuisine in the top three across all four weight sets (stable pick); however, data covers only one month and shows patterns rather than causation.
2	South Indian	0.3730	442.5410	4.1838 / 5	122	Not stable across all four weight sets; recommend small-scale experiments or pilots before larger investment.
3	Mughlai	0.2326	332.2267	4.2032 / 5	75	Not stable across all four weight sets; narrow 0.0263 score lead over 4th-ranked Desserts (0.2063) and below Tier 1 average orders (382.0644). Recommend pilots before scaling.
4	Desserts	0.2063	Not provided	Not provided	Not provided	Missing order volume, rating, and restaurant count in the grounding pack; not stable across all four weight sets.
Suggested Investment Priorities
Primary Focus (Biryani): Biryani is the only stable top-three pick across all four weight sets and leads in average monthly orders per restaurant (590.3534). Within price tiers, the Mid tier leads overall (433.1409 average monthly orders, with a statistically significant difference vs. Premium at the 5% level), and Biryani | Mid is the highest-performing cuisine-price combination with at least 10 listings (627.2469 average monthly orders).

Pilot Candidates (South Indian & Mughlai): Neither cuisine remains in the top three across all four weight sets. Both should be validated through small-scale pilots rather than immediate large-scale investment. Note that the statistical test comparing Pizza versus Mughlai failed to reject the null hypothesis (
𝑝
=
0.4979
p=0.4979).

Evidence Gaps & Decision Guardrails
Missing Data: The grounding pack does not include average monthly orders, average rating, or restaurant count for Desserts. Additionally, while North Indian has the highest total monthly orders (97,609 across 192 restaurants), its base investment score and average rating are not provided, so it cannot be ranked in the table.

Causation & Timeframe: These rankings reflect a single month of data and indicate observed patterns, not cause and effect. High rankings do not guarantee that adding more restaurants will increase order volume. Final investment decisions rest with the Category Management Team.

## Question

Which three cuisines should Swiggy's category team invest in next, and how sure are we?

## Guided Response

Based on the grounding pack, the top three cuisines by base investment score are Biryani, South Indian, and Mughlai. However, confidence varies significantly across the three—only Biryani is a stable recommendation, while South Indian and Mughlai should be treated as pilot candidates.RankCuisineScoreAverage monthly orders per restaurantAverage ratingRestaurant countCaveat1Biryani0.8050590.35344.1004 / 5116Only cuisine in the top three across all four weight sets (stable pick); data covers only one month and does not establish causation.2South Indian0.3730442.54104.1838 / 5122Not stable across all four weight sets; recommend small-scale experiments or pilots before larger investment.3Mughlai0.2326332.22674.2032 / 575Not stable across all four weight sets; narrow 0.0263 lead over 4th-ranked Desserts (0.2063), below Tier 1 average orders (382.0644), and Pizza vs. Mughlai test failed to reject the null ($p = 0.4979$). Recommend pilots before scaling.How Sure Are We?Biryani (High relative stability): Biryani is the only cuisine that remains in the top three across all four weight sets (Stable pick count = 1). It also leads in average monthly orders per restaurant (590.3534), and Biryani | Mid is the highest-performing cuisine-price combination with at least 10 listings (627.2469).South Indian & Mughlai (Lower stability): Because neither stays in the top three across all four weight sets, they should be validated through small-scale pilots rather than immediate large-scale investment. Mughlai is especially sensitive to weighting given its 0.0263 score margin over Desserts (0.2063).Key Limitations & Missing Evidence:One-month snapshot & no causation: The data covers only one month of Tier 1 performance and reflects patterns, not cause and effect. High rankings do not guarantee that adding more restaurants will increase orders.Incomplete comparisons: The grounding pack does not provide order volume, ratings, or restaurant counts for Desserts, nor does it provide a base investment score or average rating for North Indian (which has the highest total monthly orders at 97,609 across 192 restaurants).These rankings serve as initial recommendations for further validation; the Category Management Team makes the final investment decision.