# Employee Data Analytics

Python project for employee data processing, statistical analysis, and automated CSV reporting.

## Project Overview

This project analyzes employee information stored in CSV files. It processes employee records, groups data by job role, calculates statistical metrics, identifies the highest and lowest employee counts, and generates automated reports.

## Project Objectives

- Read and process employee data from CSV files.
- Group employees by job role.
- Count employees and skills by role.
- Calculate average skills per employee.
- Identify roles with the highest and lowest number of employees.
- Generate a ranking based on average skills and employee count.
- Export analytical results into CSV reports.

## Technologies Used

- Python
- CSV module
- Dictionaries and Lists
- Loops and Conditional Statements
- Lambda Functions
- Sorting and Data Aggregation
- CSV Report Automation

## Project Structure

```text
python-employee-data-analytics/
│
├── data/
│   └── empleados.csv
│
├── reports/
│   ├── ranking_roles.csv
│   └── estadisticas_roles.csv
│
├── analisis_empleados.py
└── README.md
```

## Generated Reports

| Report | Description |
|---|---|
| ranking_roles.csv | Ranking of job roles based on average skills and employee count. |
| estadisticas_roles.csv | Statistical summary grouped by job role. |

## How to Run

1. Clone this repository.
2. Make sure Python is installed.
3. Run the following command from the project directory:

```bash
python analisis_empleados.py
```

## Skills Demonstrated

- Data processing
- Data aggregation
- Statistical analysis
- Automated reporting
- Python programming
