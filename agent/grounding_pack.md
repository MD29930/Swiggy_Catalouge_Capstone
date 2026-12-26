# grounding pack

## grounding data
1. Tier 1 restaurant count 1257. Source: `outputs/part_a_results.txt`.
2. Total monthly orders across Tier 1 restaurants: 480,255. Source: `outputs/part_a_results.txt`.
3. Average monthly orders per Tier 1 restaurant: 382.0644. Source: `outputs/part_a_results.txt`.
4. Biryani has the highest average monthly orders per restaurant: 590.3534. Source: `outputs/part_b_cuisine_table.csv`.
5. Biryani: average rating = 4.1004/5; restaurant count = 116. Source: `outputs/part_b_cuisine_table.csv`.
6. South Indian: 442.5410 average monthly orders per restaurant, average rating 4.1838/5, and 122 restaurant listings. Source: `outputs/part_b_cuisine_table.csv`.
7. Mughlai: 332.2267 average monthly orders per restaurant, average rating 4.2032/5, and 75 restaurant listings. Source: `outputs/part_b_cuisine_table.csv`.
8. North Indian has the highest total monthly orders: 97,609 across 192 restaurants. Source: `outputs/part_b_cuisine_table.csv`.
9. Mid has the highest average monthly orders among price tiers: 433.1409. Source: `outputs/part_b_results.txt`.
10. Biryani | Mid has the highest average monthly orders among cuisine-price combinations with at least 10 listings: 627.2469. Source: `outputs/part_b_results.txt`.
11. The Premium versus Mid one-sided Welch test rejects the null hypothesis at the 5% significance level. The Pizza versus Mughlai test fails to reject the null hypothesis (p = 0.4979). Source: `outputs/part_b_results.txt`.
12. Base ranking: Biryani (0.8050), South Indian (0.3730), and Mughlai (0.2326). Source: `outputs/part_c_results.txt`.
13. Biryani is the only cuisine that remains in the top three across all four weight sets. Stable pick count = 1. Source: `outputs/part_c_results.txt`.
14. Mughlai ranks third (0.2326) and Desserts fourth (0.2063), a score gap of 0.0263. Source: `outputs/part_c_scores.csv`.

## Decision Guidelines
1. Rank cuisines from highest to lowest base investment score.
2. Prioritize cuisines that remain in the top three across all four weight sets, as their recommendations are more stable.
3. Recommend small-scale experiments or pilots for less stable cuisines before investing on a larger scale.
4. Treat rankings as initial recommendations for further validation, not guaranteed investment outcomes. The data covers only one month and does not establish causation.