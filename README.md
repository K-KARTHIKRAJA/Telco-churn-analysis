# Telco Customer Churn Analysis

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)

**Day 3 of #6Days6Skills6Creations (Data Analytics)**

A telecom company loses about 1 in 4 customers. This project finds **who is leaving, why the pattern matters, and what the business can do about it**.

![Churn Dashboard](output/churn_dashboard.png)

## Business question
Which customer segments churn the most, and how much revenue does that put at risk?

## Dataset
- **Source:** IBM Telco Customer Churn sample dataset (Kaggle)
- **Size:** 7,043 customers, 21 columns
- **Target:** `Churn` (Yes/No)
- **Features:** contract type, tenure, internet service, payment method, monthly and total charges, demographics

## Headline numbers

| Metric | Value |
|---|---|
| Customers analyzed | 7,043 |
| Customers churned | 1,869 |
| Overall churn rate | 26.5% |
| Average monthly charge | $64.76 |
| Monthly revenue lost to churn | $139,131 |

## Key findings

| Segment | Highest-churn group | Churn rate | Comparison |
|---|---|---|---|
| Contract | Month-to-month | 42.7% | 2.8% on two-year contracts |
| Tenure | First 12 months | 47.4% | 9.5% after 4+ years |
| Internet service | Fiber optic | 41.9% | 19.0% for DSL |
| Payment method | Electronic check | 45.3% | 15.2% for automatic credit card |
| Age group | Senior citizens | 41.7% | 23.6% for non-seniors |

**Main takeaway:** churn is concentrated in new, month-to-month customers who pay by electronic check. Retention effort should start there.

## Recommendations
1. **Move customers to longer contracts.** Offer discounts or perks for switching from month-to-month to 1-2 year plans.
2. **Fix the first year.** Run onboarding calls, welcome offers and early check-ins, since nearly half of new customers leave within 12 months.
3. **Encourage automatic payments.** Customers on automatic payment methods churn far less than electronic check users.
4. **Review fiber optic service.** Investigate pricing and service quality, since churn is more than double that of DSL.
5. **Build a senior-friendly support plan.** Seniors churn at a much higher rate and may need simpler plans or better support.

## Methods
1. **Data cleaning:** `TotalCharges` loaded as text because 11 cells were blank. These were new customers with tenure 0 (not yet billed), so they were converted to numeric and filled with 0.
2. **Data checks:** confirmed no duplicate customer IDs.
3. **Feature engineering:** created a 0/1 churn flag and grouped tenure into four bands.
4. **Segment analysis:** used `groupby` with the mean of the churn flag to get the churn rate per segment.
5. **Visualization:** built a 6-chart dashboard in Matplotlib, with the worst segment highlighted in red.
6. **Auto-generated insights:** the script writes its findings to `output/insights.txt`.

## Limitations
- This is **descriptive analysis**. It shows association, not proven cause.
- Segments overlap (for example, month-to-month customers are often also new customers), so the effects are not independent.
- No predictive model yet.

## Next steps
- Build a churn prediction model (logistic regression or random forest).
- Rank customers by churn risk and test retention strategies.
- Wrap the dashboard in an interactive Streamlit app.

## Project structure
```
telco-churn-analysis/
├── data/
│   └── Telco-Customer-Churn.csv
├── output/
│   ├── churn_dashboard.png
│   └── insights.txt
├── churn_analysis.py
├── requirements.txt
└── README.md
```

## How to run
```
git clone https://github.com/K-KARTHIKRAJA/telco-churn-analysis.git
cd telco-churn-analysis
py -m pip install -r requirements.txt
py churn_analysis.py
```
The script prints the KPIs and insights, then saves the dashboard and insights file in `output/`.

## Tools
Python 3.12, Pandas, Matplotlib

## Author
**Karthikraja K**, aspiring Data Analyst based in Chennai, India
- GitHub: [K-KARTHIKRAJA](https://github.com/K-KARTHIKRAJA)
- LinkedIn: (https://www.linkedin.com/in/karthikraja-k-data-analyst)

## Challenge progress
- Day 1: AI Spam Message Detector
- Day 2: [Expense Tracker App](https://expense-tracker-7.streamlit.app/) ([code](https://github.com/K-KARTHIKRAJA/expense-tracker))
- Day 3: Telco Churn Analysis (this project)
