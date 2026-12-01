# Customer Churn & Retention Intelligence
Interactive dashboard for churn patterns, contracts, tenure, service mix and monthly revenue at risk.

## Run (Windows PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```
Dataset: 2,400 synthetic customer records. Churn was generated with an illustrative probabilistic pattern, not a predictive model and not real telecom data.

Power BI DAX:
```DAX
Total Customers = DISTINCTCOUNT(Customers[Customer_ID])
Churned Customers = CALCULATE([Total Customers],Customers[Churn]="Yes")
Churn Rate = DIVIDE([Churned Customers],[Total Customers])
Monthly Revenue = SUM(Customers[Monthly_Charges])
Monthly Revenue at Risk = CALCULATE([Monthly Revenue],Customers[Churn]="Yes")
Average Tenure = AVERAGE(Customers[Tenure_Months])
```
