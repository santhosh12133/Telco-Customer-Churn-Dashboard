# Telco customer churn dashboard

Explore how customer counts, churn, billing and service use vary across telecom customers. The Power BI report has two pages. You can view the screenshots below without installing Power BI Desktop.

[Power BI report](Telco_Churn_Dashboard.pbix) · [Python data preparation](clean_data.py) · [Tests](test_clean_data.py) · [Source dataset on Kaggle](https://www.kaggle.com/blastchar/telco-customer-churn)

## Report preview

![Customer counts, monthly charges and account characteristics in Power BI](screenshots/customer-overview.png)

[View the service analysis screenshot](screenshots/service-analysis.png)

The first page groups customers by churn and account attributes. The second explores service subscriptions and monthly charges. Some visuals sum category codes. Those totals should not be interpreted as revenue or churn rates.

## Reproduce a churn summary

Download the original Telco Customer Churn CSV from the source above. With Python 3.10 or later, run the commands below from the repository root. No additional packages are required.

```bash
python -m unittest -v
python clean_data.py WA_Fn-UseC_-Telco-Customer-Churn.csv
```

The script checks identifiers and labels, fills blank total charges with the median and writes `cleaned_churn_data.csv`. It reports the number of customers who left divided by the number of customers in each contract group. Use `--output` to choose another destination.

This script keeps the original category labels. It is a separate, reproducible analysis. The saved report uses encoded categories and may require different transformations to refresh. The original CSV and model training code are absent from this repository. The [original notes](notes/) describe earlier work. Their model scores have not been reproduced here.
