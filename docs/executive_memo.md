# Executive Memo

**To:** Swiggy Category Lead

## Problem
The Category Team needs to decide which cuisines to prioritize for investment across Tier 1 cities. The cleaned dataset contains 1,257 restaurants and 480,255 monthly orders. The decision matters because investment should target cuisines with strong demand per restaurant, not simply those with the most listings.

## Challenge
The raw dataset contained 45 exact duplicate rows, which could inflate restaurant counts and order totals if not removed. North Indian has the highest total monthly orders (97,609), but Biryani has the highest average monthly orders per restaurant (590.3534). The investment ranking therefore considers average orders, average rating and restaurant count rather than total demand alone. The data shows an association between cuisine and demand, not why demand differs (cause unknown).

## Resolution
I would prioritize Biryani because it has the highest base investment score (0.8050) and is the only cuisine that remains in the top three under all four weight sets. South Indian (0.3730) and Mughlai (0.2326) are the other two base picks, but neither is stable across all weight sets. Mughlai is only 0.0263 points ahead of Desserts (0.2326 − 0.2063), making third place a close call.

I recommend smaller-scale pilots for South Indian and Mughlai before broader investment. The data covers only one month, so seasonal changes could alter the ranking.

**Next step:** The Category Team should scope Biryani validation and the two pilots, with a proposed review checkpoint of 31 January 2027 before making a wider investment decision.