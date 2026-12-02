
# Weekly Sales Report Pipeline

## Project Overview
This project automates the generation of a weekly sales summary report using Python, CSV data, and Power BI.

The pipeline reads sales data, calculates revenue, summarizes sales by category, and saves the report for dashboard analysis.

## Tools and Technologies
- Python
- Pandas
- CSV
- Power BI
- Windows Task Scheduler

## Project Structure
```text
NEXLEVR_Advanced_Task1_Report_Pipeline/
├── data/
│   └── weekly_sales.csv
├── scripts/
│   └── weekly_report.py
├── reports/
│   ├── weekly_sales_report.csv
│   └── pipeline_log.txt
├── screenshots/
├── run_weekly_report.bat
└── README.md
```

## Pipeline Workflow
1. Read sales data from the CSV file.
2. Convert order dates into date format.
3. Calculate revenue using quantity multiplied by unit price.
4. Summarize quantity, revenue, and orders by category.
5. Export the summary as a CSV report.
6. Use the generated report in Power BI.
7. Schedule the batch file to run weekly using Windows Task Scheduler.

## How to Run
Activate the virtual environment and run:

```powershell
python scripts/weekly_report.py
```

Or double-click:

```text
run_weekly_report.bat
```

## Report Output
The generated report includes:
- Category
- Total quantity sold
- Total revenue
- Total orders

## Power BI Dashboard
The dashboard includes:
- Total Revenue
- Total Quantity Sold
- Total Orders
- Revenue by Category
- Quantity Sold by Category
- Revenue Contribution by Category
- Orders by Category
- Category Sales Summary

## Automation
Windows Task Scheduler is configured to run the batch file weekly.

The current pipeline uses sample sales data stored in a CSV file. The CSV must be updated with new sales data for the report to reflect new transactions.

## Project Status
Completed a working Python-based sales reporting pipeline with scheduled execution and Power BI reporting.

## 🖼️ Dashboard Screenshots

### Project Folder

![Project Folder](screenshots/Screenshot1.jpg)

### Python Script

![Python Script](screenshots/Screenshot2.jpg)

### Successful Execution

![Successful Execution](screenshots/Screenshot3.jpg)

### Power BI Dashboard

![Power BI Dashboard](screenshots/Screenshot4.jpg)

### Task Scheduler

![Task Scheduler](screenshots/Screenshot2.jpg)


## 👨‍💻 Author

**Neeraj J**
