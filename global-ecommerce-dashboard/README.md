# 🌍 Global E-Commerce Performance Dashboard

## 🧭 Project Overview
This project analyzes global e-commerce data to uncover patterns in revenue, profit, and customer behavior across regions.  
It demonstrates a complete data analytics workflow: **data cleaning (Python)** → **data querying (SQL)** → **visual insights (Power BI)**.

---

## 🧩 Tools Used
- **Python (Pandas, Matplotlib, Seaborn)** – Data cleaning & EDA  
- **SQL (PostgreSQL / SQLite)** – Data querying & aggregation  
- **Power BI / Tableau** – Interactive dashboard visualization  
- **GitHub** – Version control & portfolio hosting

---

## 🧹 Data Cleaning (Python)
Notebook: `notebooks/01_data_cleaning_and_eda.ipynb`

### Key Steps
- Removed duplicates & missing values  
- Converted dates → proper datetime format  
- Created new fields (`Shipping_Days`, `Profit_Margin`)  
- Filtered out sales outliers (top 1%)  

---

## 🧠 Exploratory Data Analysis
Analyzed:
- Sales & profit by region and category  
- Discount vs Profit correlation  
- Monthly sales trend  
- Customer segmentation  

**Example Insight:**  
> “The Technology category drives 45% of profit, while Furniture suffers due to high discount rates.”

---

## 🧮 SQL Analysis
File: `sql/analysis_queries.sql`

### Example Queries:
```sql
-- Total Revenue by Region
SELECT Region, SUM(Sales) AS Total_Revenue
FROM Orders
GROUP BY Region
ORDER BY Total_Revenue DESC;

-- Profit Margin by Category
SELECT Category, ROUND(SUM(Profit)/SUM(Sales)*100,2) AS Profit_Margin
FROM Orders
GROUP BY Category;
