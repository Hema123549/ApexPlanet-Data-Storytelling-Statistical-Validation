# Hypothesis Testing Report

## 1. Business Problem

The objective is to determine whether average customer spending differs significantly between male and female customers.

## 2. Hypotheses

**Null Hypothesis (H0):** There is no significant difference in average customer spending between male and female customers.

**Alternative Hypothesis (H1):** There is a significant difference in average customer spending between male and female customers.

## 3. Statistical Method

- Test: Independent Samples Welch's T-Test
- Significance Level: 0.05
- Confidence Level: 95%
- Analysis Level: Customer-level aggregated spending
- Customer records were grouped using Customer_ID to ensure each customer was counted once.

## 4. Descriptive Statistics

| Metric | Male | Female |
|---|---:|---:|
| Number of Customers | 468 | 445 |
| Average Spending | ₹143,641.79 | ₹138,779.51 |
| Standard Deviation | ₹118,103.48 | ₹118,420.22 |

## 5. Hypothesis Test Results

| Metric | Result |
|---|---:|
| T-Statistic | 0.6209 |
| P-Value | 0.534797 |
| Significance Level | 0.05 |
| Mean Difference | ₹4,862.28 |
| 95% CI Lower Bound | -₹10,505.79 |
| 95% CI Upper Bound | ₹20,230.35 |

## 6. Statistical Interpretation

The p-value (0.534797) is greater than the significance level (0.05).

Therefore, we fail to reject the null hypothesis.

The 95% confidence interval includes zero, indicating that the observed difference is not statistically significant at the 5% significance level.

## 7. Business Insights

- Male customers have a slightly higher observed average spending.
- The difference is not statistically significant.
- Gender alone is not a reliable basis for customer targeting decisions.

## 8. Business Recommendations

- Explore customer purchasing behaviour.
- Investigate product category preferences.
- Focus on high-value customer segments.
- Use customer segmentation to develop targeted marketing strategies.
- Conduct further analysis to identify meaningful revenue opportunities.

## 9. Conclusion

The customer-level Welch's Independent Samples T-Test found insufficient statistical evidence of a significant difference in average spending between male and female customers.

The business should consider additional customer and product-level factors before developing targeted sales strategies.