# KPI Tree

- **North Star: Monthly orders across Tier 1 listings** (`total_monthly_orders`) — **480,255**. Owner: Category team.
  - **Tier 1 restaurant count** (`tier1_rows`) — **1,257**. Owner: Category team.
    - If the average monthly orders per restaurant remains constant, increasing the number of listed restaurants increases total monthly orders.
    - **Mid-tier restaurant count** (`tier_Mid`) — **582**. Owner: Category team.
      - Adding a new Mid-tier restaurant increases the Tier 1 restaurant count, but moving an existing Tier 1 restaurant into Mid does not.
  - **Average monthly orders per restaurant** (`mean_monthly_orders`) — **382.0644**. Owner: Category team.
    - With the restaurant count fixed, a higher average means a higher total.

**Formula:** `total_monthly_orders = tier1_rows × mean_monthly_orders`

**Calculation:** 1,257 × 382.0644 = 480,254.9508, which rounds to **480,255**. The small difference comes from using the printed average rounded to four decimal places.

## Guardrails

- **Average restaurant rating** (`mean_rating_clean`) — **4.0872 out of 5**. Owner: Category team.
  - Rapidly adding restaurants to increase total orders could reduce the average rating if the new restaurants have lower ratings.
- **Chain share** (`chain_restaurants / tier1_rows`) — **245 ÷ 1,257 ≈ 19.49%**. Owner: Category team.
  - Focusing on chain restaurants to increase orders could reduce the share of independent restaurants.
- **Blank-rating share** (`blank_rating / rows_after_dedupe`) — **109 ÷ 1,620 ≈ 6.73%**. Owner: Catalog data quality team.
  - Rapid onboarding could increase the share of listings without ratings. This metric includes all deduplicated rows across all cities, before filling blank ratings or filtering to Tier 1.

## Analysis type

- **The KPI tree in Part A is descriptive** because it summarizes the current performance of the restaurant catalog using observed data.
- **Part C is prescriptive** because it recommends which cuisines to invest in next.