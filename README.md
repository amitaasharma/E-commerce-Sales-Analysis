# E-commerce Sales Analysis 📊

## Overview
This project performs an exploratory analysis and visualization of an e-commerce sales dataset.  
The goal is to understand sales performance across products, regions, and time using basic data analysis and visualization techniques in Python.

---

## Objectives
- Analyze total sales performance
- Identify top-selling products
- Identify best-performing regions
- Visualize sales trends and distribution using charts

---

## Dataset
The dataset is provided in CSV format and contains the following key columns:
- Date – Transaction date
- Product – Product name
- Region – Sales region
- Total_Sales – Revenue generated per transaction

The dataset is stored in the `data/` folder.

---

## Tools & Technologies
- Python
- Pandas (data analysis)
- Matplotlib (data visualization)

---

## Project Structure
E-commerce-Sales-Analysis/
│
├── README.md
├── main.py
├── requirements.txt
│
├── data/
│ └── sales_data.csv
│
├── visualizations/
│ ├── product_sales_bar.png
│ ├── sales_trend_line.png
│ └── region_sales_pie.png
│
└── report/


## Visualizations
The following visualizations are generated and saved:
- **Bar Chart** – Total Sales by Product
- **Line Chart** – Sales Trend Over Time
- **Pie Chart** – Sales Distribution by Region

All charts are saved in the `visualizations/` folder.

---

## Key Insights
- Total sales revenue provides an overview of overall business performance.
- Certain products contribute more significantly to revenue.
- Sales performance varies across regions.
- Sales trends over time help identify fluctuations in demand.

---

## How to Run the Project
1. Install dependencies:
   ```bash
   pip install -r requirements.txt

2. Run the analysis:

python main.py


3. View generated charts in the visualizations/ folder and summary in the report/ folder.

Conclusion

This project demonstrates a complete data analysis workflow including data loading, cleaning, analysis, visualization, and reporting. It serves as a foundational example of using Python for real-world data visualization tasks.