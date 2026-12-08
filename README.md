# Data Storytelling & Statistical Validation

## ApexPlanet Data Analytics Internship – Task 4

### Project Overview
This project focuses on analyzing customer purchasing behaviour, understanding revenue performance, identifying valuable customer segments, and validating business assumptions through statistical hypothesis testing.

### Objectives
- Analyze customer purchasing behaviour.
- Identify valuable customer segments using RFM analysis and K-Means clustering.
- Evaluate revenue performance.
- Perform statistical hypothesis testing.
- Develop data-driven business recommendations.

### Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Statsmodels
- Scikit-learn
- PowerPoint

### Project Structure
text
Task_4_Data_Storytelling_Statistical_Validation/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│
├── outputs/
│   └── charts/
│
├── reports/
│   ├── business_story.md
│   └── hypothesis_testing_report.md
│
├── presentation/
│   └── Customer_Revenue_Intelligence_Presentation_Updated.pptx
│
├── documentation/
│
├── requirements.txt
└── README.md

### Key Findings
- Total transactions analyzed: 1,000.
- Unique customers: 947.
- Total revenue: ₹139.40 Million.
- Average customer value: ₹147,201.10.
- Four customer segments identified.
- High-value segments contributed 52.53% of total revenue.

### Hypothesis Testing
Business Question: Is there a significant difference in average customer spending between male and female customers?

Method: Independent Samples Welch's T-Test.

| Metric | Result |
|---|---:|
| Male Customers | 468 |
| Female Customers | 445 |
| Male Average Spending | ₹143,641.79 |
| Female Average Spending | ₹138,779.51 |
| T-statistic | 0.6209 |
| P-value | 0.534797 |
| Significance Level | 0.05 |

Conclusion: The test found no statistically significant difference in average customer spending between male and female customers.

### Business Recommendations
- Develop retention campaigns for high-value customers.
- Re-engage dormant customers through personalized offers.
- Encourage repeat purchases using loyalty strategies.
- Identify cross-selling opportunities.
- Focus on purchasing behaviour rather than gender-based targeting.

### How to Run
1. Clone or download this repository.
2. Install the required packages:

bash
pip install -r requirements.txt

3. Run the Python scripts from the project root directory:

bash
python src/hypothesis_testing.py

### Final Deliverable
A PowerPoint presentation titled  Customer Revenue Intelligence Presentation, supported by statistical analysis, visualizations, hypothesis testing, and business recommendations.

### Internship
ApexPlanet Software Pvt. Ltd. – Data Analytics Internship