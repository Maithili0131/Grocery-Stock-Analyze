# Grocery Stock & Unsold Product Analyzer

## 1. Project Overview

The Grocery Stock & Unsold Product Analyzer is a Python-based web application designed to help grocery stores monitor inventory, identify slow-moving products, and make better stock management decisions.

The application helps identify slow-moving products, monitor expiry dates, track damaged stock, and generate inventory reports.

The application analyzes product stock and sales data to generate useful inventory recommendations.

## 2. Problem Statement

Small grocery stores may face difficulties identifying products that are not selling regularly. Excess stock can occupy storage space and increase the risk of products remaining unsold.

This project provides a simple dashboard to analyze inventory and highlight products that may need attention.

## 3. Objectives

- Monitor grocery product inventory.
- Identify slow-moving and good-moving products.
- Calculate average daily sales.
- Estimate the number of days current stock may last.
- Generate inventory recommendations.
- Allow users to download an inventory analysis report.

## 4. Technologies Used

- Python
- Streamlit
- Pandas
- CSV

## 5. Features

- Interactive dashboard.
- Total product and stock overview.
- Product inventory table.
- Product search and category filters.
- Inventory charts.
- Slow-moving product identification.
- Smart stock recommendations.
- Downloadable CSV report.
- Basic input data validation.
- Expiry Tracking: Identifies expired products and products expiring within the next 7 days.
- Damaged Stock Tracking: Records damaged product quantities and calculates available stock.

## 6. Project Structure

```text
Grocery-Stock-Analyzer/
│
├── app.py
├── products.csv
├── test_logic.py
├── requirements.txt
├── README.md
│
└── screenshots/
    ├── dashboard.png
    ├── product_inventory.png
    ├── smart_recommendations.png
    ├── download_report.png
    ├── expiry_tracking.png
    ├── damaged_stock.png
    └── .gitkeep
```

## 7. Installation and Execution

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
streamlit run app.py
```

## 8. Inventory Analysis Logic

The application calculates:

**Average Daily Sales**

Weekly Sales / 7

**Days of Stock**

Current Stock / Average Daily Sales

**Product Status**

- Slow Moving: Weekly sales below 15 units.
- Good Moving: Weekly sales of 15 units or more.

**Stock Recommendations**

- No Recent Sales
- Excess Stock
- Low Stock
- Healthy Stock

## 9. Testing

The recommendation logic is tested using Python assertions.

Run the tests:

```bash
python test_logic.py
```

## 10. Dataset Information

The project includes 20 grocery product records covering biscuits, snacks, beverages, dairy, staples, and noodles. Each record contains product name, category, available stock, units sold over the last 7 days, and price.

The dataset also includes expiry dates and damaged stock quantities for testing the additional inventory features.

## 11. Screenshots

### Dashboard

![Dashboard](screenshots/dashboard.png)

### Product Inventory

![Product Inventory](screenshots/product_inventory.png)

### Smart Recommendations

![Smart Recommendations](screenshots/smart_recommendations.png)

### Download Report

![Download Report](screenshots/download_report.png)

### Expiry Tracking

![Expiry Tracking](screenshots/expiry_tracking.png)

### Damaged Stock

![Damaged Stock](screenshots/damaged_stock.png)

## 12. Future Enhancements

- Connect to a real grocery store inventory database.
- Generate automatic stock alerts.
- Add sales trend analysis.
- Integrate machine learning for demand prediction.
## 13.Project Demonstration

Watch the 3-minute project demonstration:

[**Click here to watch the Grocery Stock Analyzer Demo**](https://drive.google.com/file/d/1Aj3SlOpRVBs9lJNjHnwCKwHQxv1gQn4I/view?usp=sharing)

## 14. Author

**Maithili Madhavi**

B.E. Computer Engineering  
A. C. Patil College of Engineering  
2027 Batch
