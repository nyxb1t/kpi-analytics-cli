# KPI Analytics CLI

A Python-based Command Line Interface (CLI) application for querying telecom KPI data from a dataset. The application allows users to list available KPI names, search KPI values using KPI Name, Technology, and Circle, supports case-insensitive searches, handles invalid inputs gracefully, and logs application activity.

---

## Features

* List all available KPI names
* Query KPI values using:

  * KPI Name
  * Technology
  * Circle
* Case-insensitive search
* Robust error handling
* Application logging
* Modular project structure
* Ready for AWS EC2 deployment

---

## Project Structure

```text
kpi-analytics-cli/
│
├── data/
│   └── National_Report_VI_1.1_PANINDIA_MultiVendor.csv
│
├── logs/
│   └── app.log
│
├── screenshots/
│
├── src/
│   ├── analytics.py
│   ├── config.py
│   ├── main.py
│   └── utils.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Requirements

* Python 3.10+
* pandas

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Navigate to the source directory:

```bash
cd src
```

Run:

```bash
python main.py
```

---

## Menu

```text
===== KPI ANALYTICS APPLICATION =====

1. List Available KPI Names
2. Query KPI
3. Exit
```

---

## Logging

All application activity is stored in:

```text
logs/app.log
```

The logger records:

* User queries
* Successful KPI lookups
* Invalid inputs
* Application startup
* Application shutdown

---

## Future Improvements

* AWS EC2 deployment
* KPI autocomplete suggestions
* REST API using Flask/FastAPI
* Docker support

---

## Author

Prachi Sinha
