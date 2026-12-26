# data dictionary

| Table | Column | Meaning | Unit / Allowed Values | Owning Team | Data-Quality Risk |
|  ---  |   ---  |   ---   |           ---         |     ---     |        ---        |
| restaurants_raw | restaurant_id | uniqe id assigned to each restaurant | numeric id (no unit) | Category Team | duplicate ids could match orders to the wrong restaurant or combine separate listings |
| restaurants_raw | restaurant_name | name of the restaurant shown on the lisitng | text (no unit) | Category Team | different restaurants can share same name, so name based matching could combine them incorrectly |
| restaurants_raw | city | name of the city where restaurant is based | text (no unit) | Category Team | incosistent city names can split one city into multiple groups and distrot city level count. Standardizing reduce the labels from 24 to 12. | 
| restaurants_raw | cuisine | cuisin category assigned to the restaurant listing | text (no unit) | Category Team | incosistent cuisin labels can split one cuisin into multiple groups and distrot cuisin level order totals. Stanadrdizing reduce lable form 21 to 12. |
| restaurants_raw | price_for_two | cost of a meal for two people in that restaurant | indian rupee (INR) | Category Team | 13 prices exceeded 3000 rupees after deleting duplicates. Leaving them uncorrected could skew price Tier counts | 
| restaurants_raw | rating | average customer rating for the restaurant | rating out of 5,may be blank in the raw data | Category Team |after de duplication 14 ratings were above 5 and invalid. While 109 were balnk or missing. Treating either incorrectly could distort rating matrics |
| restaurants_raw | rating_count | number of customer ratings recieved by the restaurant | count of ratings (whole number, 0 or more) | Category Team | an overstated rating count can make a rating look supported by more customer feedbacks then it really is |
| restaurants_raw | monthly_orders | number of orders restaurant receives in a month | orders per month (whole number, 0 or more) | Category Team | after removing duplicates 13 monthly order counts were negative. Negative orders could understate totals and can distrot the kpi tree. |
| restaurants_raw | is_chain | indicates whether a restaurant belongs to a chain | Yes or No (text) | Category Team | after removing duplicates 89 values were not exactly Yes or No. inconsistent labels can distort the chain share |
