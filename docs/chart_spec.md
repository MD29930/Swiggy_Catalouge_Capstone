# Chart Specification

## Chart 1: Investment score comparison

- Question: Which cuisines have the highest investment scores, and how close are third and fourth place?
- Chart type: Bar chart (comparison across categories).
- X-axis: Cuisine.
- Y-axis: Base investment score (unitless).
- Baseline: Zero, so bar lengths accurately represent the scores without exaggerating differences.
- Colour: Highlight Biryani in blue and use neutral grey for the other cuisines. Include a stability label so the distinction does not depend on colour alone.
- Source: `outputs/part_c_scores.csv`.

| Cuisine | Base investment score |
|---|---:|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |

## Chart 2: Rating versus monthly orders

- Question: How do average rating and average monthly orders per restaurant vary across the three shortlisted cuisines?
- Chart type: Scatter plot (relationship between two numerical variables).
- X-axis: Average rating (out of 5).
- Y-axis: Average monthly orders per restaurant (orders per month).
- Baseline: Zero is not required because point positions, rather than bar lengths, represent values. Show the full 0–5 rating scale and clearly label the order axis.
- Colour: Blue for Biryani and neutral grey for the other two, with each point labelled by cuisine. Do not rely on colour alone.
- Source: `outputs/part_b_cuisine_table.csv`.
- Limitation: Three points provide an exploratory comparison, not proof of correlation or causation.

| Cuisine | Average rating | Average monthly orders per restaurant |
|---|---:|---:|
| Biryani | 4.1004 | 590.3534 |
| South Indian | 4.1838 | 442.5410 |
| Mughlai | 4.2032 | 332.2267 |

## Chart 3: Distribution of restaurant listings by price tier

- Question: How are Tier 1 restaurant listings distributed across price tiers?
- Chart type: Bar chart (comparison of categorical frequencies).
- X-axis: Price tier, ordered Budget, Mid, Premium and Luxe.
- Y-axis: Number of restaurant listings (count).
- Baseline: Zero, so differences in bar heights accurately represent differences in counts.
- Colour: Use the same blue for all four bars. Different shades could misleadingly suggest differences in restaurant counts; bar height and numeric labels communicate magnitude instead.
- Source: `outputs/part_a_results.txt`.

| Price tier | Restaurant count |
|---|---:|
| Budget | 427 |
| Mid | 582 |
| Premium | 203 |
| Luxe | 45 |

## Dashboard layout and interaction

Use a tiled dashboard with the investment score comparison at the top and the two supporting charts beneath it. Fixed tiles prevent overlap and keep the layout consistent. Provide a cuisine selector for the three shortlisted cuisines; selecting a cuisine in the ranking chart highlights its corresponding point in the scatter plot. Desserts remains visible in the ranking for the third-versus-fourth score comparison. Keep the price-tier distribution unchanged to provide overall Tier 1 context, and allow the reader to clear the selection to return to the full view.