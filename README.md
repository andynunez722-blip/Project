# Project (Marketing Campaign Dashboard)

This Flask application provides customer information from the Marketing Campaign dataset. This application consists of a bar plot that represents the count of customers having varying levels of education.

## Dataset-database

The source dataset is [the Marketing Campaign dataset on Kaggle](https://www.kaggle.com/datasets/rodsaldanha/arketing-campaign). The application takes the cleansed data from the `customers` table in `database/project.db`.

| Column | SQLite type | Description |
| --- | --- | --- |
| `id` | INTEGER | Unique customer ID and primary key |
| `education` | TEXT | Customer's education level |
| `income` | REAL | Yearly household income |
| `num_web_purchases` | INTEGER | Number of purchases made through the website |
| `response` | INTEGER | Whether the customer accepted the last campaign offer (1 = yes, 0 = no) |

## Executing the Project

Install Python, and then open a terminal inside the project folder and run the following command:

```bash
python -m pip install -r requirements.txt
python website/app.py
```

This project uses Flask and pandas. There is support for SQLite within Python. The graph uses Chart.js and hence the internet must be connected for the graph to appear.

Open http://127.0.0.1:5000 in your browser. Click **Show Records** to load the customer table from SQLite. Scroll to the bottom of the table to see the chart.

## Marketing Campaign Dashboard project Screenshots

### Dashboard prior to “Show Records” click
![Dashboard with the Show Records button](screenshots/6dashboardbefore.png)

### Customer data after clicking on "Show Records"
![Customer table with five columns](screenshots/7dashboardrecords.png)

### Classification of Clients by Education Level
![Bar chart of customer counts by education level](screenshots/8dashboardgraph.png)

### -Contributor:

Andrea Sanchez Nunez
