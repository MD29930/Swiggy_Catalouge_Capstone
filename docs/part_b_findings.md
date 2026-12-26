# Part B Findings

## Orders by cuisine

- North Indian had the highest total, with 97,609 monthly orders across 192 restaurant listings.
- Biryani had the highest average, with 590.3534 monthly orders per restaurant across 116 listings.

North Indian had more listings than Biryani, which helps explain why it led in total orders even though Biryani led in average orders per restaurant.

## Orders by price tier and cuisine–price combination

The Mid tier led among price tiers, with 433.1409 average monthly orders per restaurant. Among combinations with at least 10 listings, Biryani in the Mid tier had the highest average, at 627.2469 monthly orders per restaurant.

## Test 1: Premium vs. Mid

- **Null hypothesis (H₀):** Premium restaurants average at least as many monthly orders per restaurant as Mid-tier restaurants.
- **Alternative hypothesis (H₁):** Premium restaurants average fewer monthly orders per restaurant than Mid-tier restaurants.

The p-value (approximately 5.11 × 10⁻¹¹) is below 0.05, so we reject the null hypothesis. This gives evidence that Premium restaurants average fewer monthly orders per restaurant than Mid-tier restaurants.

A Type I error would mean concluding that Premium restaurants average fewer monthly orders than Mid-tier restaurants when, in fact, the Premium average is at least as high.

## Test 2: Pizza vs. Mughlai

Here, μ is the average monthly orders per restaurant for each cuisine.

- **Null hypothesis (H₀):** μ(Pizza) ≥ μ(Mughlai).
- **Alternative hypothesis (H₁):** μ(Pizza) < μ(Mughlai).

The p-value (0.4979) is greater than 0.05, so we fail to reject the null hypothesis. There is not enough evidence that Pizza restaurants average fewer monthly orders per restaurant than Mughlai restaurants. This does not prove that Pizza’s average is equal to or higher than Mughlai’s.

In a Type II error, Pizza’s true average monthly orders per restaurant are lower than Mughlai’s, but the test fails to reject the null hypothesis and misses that difference.

## Lurking variable

Location could influence both restaurant pricing and demand for orders, so it could help explain the observed difference in average monthly orders per restaurant between the Mid and Premium tiers without price itself causing that difference.