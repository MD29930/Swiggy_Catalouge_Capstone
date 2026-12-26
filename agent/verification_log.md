# Verification Log

## Guided response checks

| Claim | Source file | Evidence | Verdict |
|---|---|---|---|
| Top three picks are Biryani, South Indian and Mughlai | outputs/part_c_results.txt | pick_1 = Biryani; pick_2 = South Indian; pick_3 = Mughlai | Supported |
| Biryani has the highest base score | outputs/part_c_results.txt | pick_1_score = 0.8050 | Supported |
| South Indian averages 442.5410 monthly orders per restaurant | outputs/part_b_cuisine_table.csv | mean_orders = 442.5410 | Supported |
| Mughlai has an average rating of 4.2032 | outputs/part_b_cuisine_table.csv | mean_rating = 4.2032 | Supported |
| Biryani is the only stable pick | outputs/part_c_results.txt | stable_in_all_four = Biryani; count_stable_in_all_four = 1 | Supported |
| Mughlai leads Desserts by 0.0263 | outputs/part_c_scores.csv | 0.2326 - 0.2063 = 0.0263 | Supported |
| Pizza versus Mughlai fails to reject the null hypothesis | outputs/part_b_results.txt | p = 0.4979 > 0.05; reject H0 = no | Supported |

## Defects identified

| Claim from baseline | Evidence check | Verdict |
|---|---|---|
| Pahari orders grew 9x year-on-year | outputs/part_a_results.txt and outputs/part_b_cuisine_table.csv cover a one-month Tier 1 dataset, not year-on-year growth. | Unsupported |
| Mexican and Tex-Mex received 16 million orders in 2025 | outputs/part_a_results.txt gives 480,255 total monthly Tier 1 orders, not national annual order figures. | Unsupported |

## Baseline versus guided comparison

The baseline relied on outside information that was not supported by the project data, whereas the guided response used the actual analysis results. The guided response distinguished Biryani as the stable recommendation and South Indian and Mughlai as less stable picks requiring pilot tests. Grounding improved the evidence behind the recommendations, but the one-month data limitation remains and the analysis does not establish causation.