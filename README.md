# Retail Sales Analysis

A Python data analysis project that explores retail sales data, calculates revenue and product performance, cleans the dataset, and creates visualisations for business insights.

## Features

- Loads raw sales data from CSV
- Calculates revenue using quantity and unit price
- Cleans missing values and duplicate records
- Generates the cleaned sales dataset
- Calculates total, average, product, category, and monthly revenue
- Identifies the best-selling product and top-performing category and month
- Creates charts for:
  - Monthly revenue
  - Product sales
  - Revenue by category
  - Daily sales trend

## Project Structure

```text
retail-sales-analysis/
├── data/
│   ├── sales_data.csv
│   └── cleaned_sales_data.csv
├── visualisations/
│   ├── monthly_sales (2).png
│   ├── product_sales (1).png
│   ├── category_revenue.png
│   └── daily_sales_trend.png
├── retail_analysis.py
├── .gitignore
└── README.md
```

## Technologies

- Python 3
- pandas
- Matplotlib

## Installation

Clone the repository:

```bash
git clone https://github.com/kedibone552/Data-Analysis-portfolio.git
cd Data-Analysis-portfolio
```

Install the required libraries:

```bash
python -m pip install pandas matplotlib
```

## Usage

Run the analysis from the project directory:

```bash
python retail_analysis.py
```

The script prints dataset summaries and business insights in the terminal. It also creates visualisations in the `visualisations` folder and saves the cleaned dataset to `data/cleaned_sales_data.csv`.

## Example Insights

The script calculates:

- Total revenue
- Average revenue
- Total quantity sold
- Revenue by product
- Revenue by category
- Monthly revenue
- Best-selling product
- Highest-revenue product
- Best-performing month
- Highest-revenue category

## Data Columns

The source dataset contains:

- `Order_ID`
- `Date`
- `Product`
- `Category`
- `Quantity`
- `Unit_Price`

The cleaned dataset also includes:

- `Revenue` — calculated as `Quantity × Unit_Price`

## Author

Kedibone

## Visualisations

### Monthly Revenue

![Monthly Retail Revenue](visualisations/monthly_sales%20%282%29.png)

### Best-Selling Products

![Best-Selling Products](visualisations/product_sales%20%281%29.png)

### Revenue by Product Category

![Revenue by Product Category](visualisations/category_revenue.png)

### Daily Retail Sales Trend

![Daily Retail Sales Trend](visualisations/daily_sales_trend.png)
