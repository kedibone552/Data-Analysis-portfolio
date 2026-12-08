# Retail Sales Analysis

A Python data analysis project that explores retail sales data, calculates revenue and product performance, cleans the dataset, and creates visualisations for business insights.

## Executive Summary

This project analyses five months of retail transaction data to identify sales performance, customer demand, revenue trends, and growth opportunities. The analysis converts raw CSV records into a cleaned dataset and presents both operational metrics and visual business insights.

## Key Performance Indicators

| Metric | Result |
|---|---:|
| Total revenue | R89,000 |
| Average revenue per transaction | R5,933.33 |
| Total units sold | 57 |
| Highest-revenue product | Laptop — R51,000 |
| Best-selling product by quantity | Mouse — 23 units |
| Highest-revenue category | Electronics — R70,200 |
| Best-performing month | March — R29,300 |

## Business Insights

- **Electronics dominate revenue:** Electronics generated R70,200, representing approximately 78.9% of total revenue. This category should remain the primary focus for inventory investment and promotion.
- **The Laptop is the strongest premium product:** Although Mice sold the highest quantity, Laptops generated R51,000 in revenue. Laptops account for 57.3% of total revenue and are the main revenue driver.
- **Accessories have high sales volume but lower revenue:** The Mouse sold 23 units, and the Headphones sold nine units, but accessory revenue is lower because unit prices are substantially below those of electronic devices.
- **March was the peak sales month:** March recorded R29,300 in revenue, followed by January at R26,000. Campaign timing should consider these stronger periods.
- **January and March together contributed R55,300:** These two months accounted for 62.1% of total revenue, indicating significant month-to-month revenue concentration.

## Business Recommendations

1. Prioritise Laptop availability and protect stock levels for this high-value product.
2. Use bundle promotions to pair high-demand accessories with premium electronics.
3. Investigate the factors behind the strong March performance and repeat successful campaign, pricing, or stock strategies.
4. Continue monitoring monthly revenue and category performance to support data-led inventory planning.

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

## Analysis Methodology

1. Load the raw sales data with pandas.
2. Calculate revenue for every order: `Quantity × Unit_Price`.
3. Check for missing values and duplicate records.
4. Remove missing and duplicate records.
5. Convert the Date field to datetime format.
6. Save the cleaned dataset.
7. Aggregate sales by product, category, and month.
8. Generate charts with Matplotlib.
9. Summarise the findings as business insights.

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
