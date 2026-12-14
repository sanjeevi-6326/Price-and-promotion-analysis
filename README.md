# Price and Promotion Analysis

**Business question:** which discount level (5%, 10%, 15%) should the store run?
**Success metric:** units sold and revenue.
**Data:** `Grocery` from the Stat2Data R package (36 store-weeks, 12 stores). It is **simulated** to resemble a real study.

## Run
    pip install pandas scipy matplotlib
    python analysis.py

## Results
| Discount | Avg units | Revenue index |
|---|---|---|
| 5% | 203.5 | 19,333 |
| 10% | 217.8 | 19,598 |
| 15% | 213.6 | 18,155 |

- Units by discount level: ANOVA p = 0.569 (not significant).
- Units by display position: ANOVA p = 0.985 (not significant).

## Recommendation
Do not go to 15%: it shows no clear gain in units and the lowest revenue index. Use 5% as the default, and A/B test 10% against it for more weeks.

## Choices and limits
- Revenue index = units x (100 - discount %). The data has no selling price (its `Price` column is wholesale), so I assumed the same list price for all.
- 10% has the highest average, but the gap over 5% is small and could be chance.
- There is no 0% discount group, so the data cannot show whether discounting beats no discount.
- Profit cannot be calculated without the list price.

## What I would do differently next time
Include a no-discount control group, record selling price and cost, and run the test for several weeks.
