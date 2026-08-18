# 📦 Amazon E-Commerce 360° Business Case Executive Analytics Portfolio
### *Pricing, Market Opportunities, Customer Sentiment & Supply Chain Management*

[![Live Demo](https://img.shields.io/badge/Power_BI_Service-Live_Interactive_Demo-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://app.powerbi.com/view?r=eyJrIjoiM2Y1YTFlZTQtYjBiNy00OTE5LTg4ZDktMDNmOWE4MGU0Njg5IiwidCI6IjEyZDZjOWNhLWNmMzItNDRkMi04YmFlLWU2MTFjYmQ2OTQ1OCIsImMiOjl9&pageName=3dbf8841fe6ae7d8c8b0)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Power BI Desktop](https://img.shields.io/badge/Power_BI-Desktop-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-Data_Analysis_Expressions-yellow?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-Data_Engineering-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

---

## 🌟 Live Interactive Dashboard Demo
👉 **[Click Here to Explore the Full Interactive Power BI Report](https://app.powerbi.com/view?r=eyJrIjoiM2Y1YTFlZTQtYjBiNy00OTE5LTg4ZDktMDNmOWE4MGU0Njg5IiwidCI6IjEyZDZjOWNhLWNmMzItNDRkMi04YmFlLWU2MTFjYmQ2OTQ1OCIsImMiOjl9&pageName=3dbf8841fe6ae7d8c8b0)**  
*(No installation or Microsoft account required — fully interactive in your web browser)*

---

## 👤 Author & Project Metadata
* **Developed by** : **Arnaud Nyssen** — *Business Intelligence & Analytics Portfolio*
* **Dataset Scope** : Amazon Marketplace Snapshot | **6,014 Unique Products** | **$432M Monthly Revenue** | **7.89M Monthly Units**
* **Native Report File** : [`projet amazon.pbix`](projet%20amazon.pbix)
* **Architecture** : Python Automated ETL Pipeline (Regex / Pandas) ➔ Power BI Relational Star-Schema & DAX Modeling

---

## 🎯 Executive Overview & Business Case

E-commerce marketplaces generate massive volumes of unstructured and semi-structured listing data. Without robust data engineering and multi-departmental business intelligence, raw marketplace data leads to suboptimal pricing, missed acquisition opportunities, and supply chain inefficiencies.

This end-to-end portfolio project simulates an **Executive 360° Analytics Solution** answering critical business questions across four corporate departments:
1. **Finance & FP&A** : Quantify promotional price elasticity and discount cannibalization.
2. **Sales & Business Development** : Uncover untapped *"Blue Ocean"* organic merchant targets through predictive lead scoring.
3. **Marketing & Growth** : Measure the Amazon Social Proof Flywheel effect and extract high-yield listing keywords.
4. **Supply Chain & Operations** : Forecast dynamic 30/60/90-day inventory buffers and detect quality risk exposure to prevent costly customer returns.

```mermaid
flowchart LR
    A[Raw Amazon Scraped CSV<br/>42,675 Unstructured Rows] -->|clean_dataset.py<br/>Regex & Deduplication| B[Clean Dataset<br/>6,014 Unique Products]
    B -->|import.py| C[(Clean CSV & Excel<br/>resultat.xlsx)]
    C -->|Power BI Ingestion| D[Power BI Data Model<br/>DAX Measures & KPIs]
    D --> E[Page 1: Pricing & Revenue]
    D --> F[Page 2: Sales Opportunities]
    D --> G[Page 3: Marketing & Sentiment]
    D --> H[Page 4: Operations & Supply Chain]
```

---

## 🖼️ Dashboard Executive Summary & Navigation

![Summary Page](Screenshots/Screenshot%202026-08-18%20105238.png)

---

## 🛠️ Data Engineering Pipeline (`Python / Pandas`)

The raw dataset contained extensive string artifacts (e.g. `"$29.99"`, `"4.6 out of 5 stars"`, `"300+ bought in past month"`, `"10k+ bought in past month"`), missing pricing fields, and duplicate product listings.

### 🧹 Cleaning & Feature Engineering Steps ([`clean_dataset.py`](clean_dataset.py))
1. **Title Standardization** : Stripping leading/trailing whitespaces and handling null values.
2. **Rating Parsing** : Regex extraction (`([0-9\.]+)\s*out of`) converting text ratings into float values (`clean_rating`).
3. **Review Count Normalization** : Regex digit filtering (`re.sub(r'[^\d]', '', ...)`) to parse raw review counts (`clean_review_count`).
4. **Sales Velocity Extraction** : Parsing monthly buying velocity with multiplier logic (`k+` ➔ $\times 1,000$) generating `clean_units_bought_last_month`.
5. **Pricing Sanity Checks** : Cleaning monetary symbols, coercing current vs. listed prices, and enforcing logical consistency (listed price $\ge$ current price).
6. **Financial Metrics Calculation** :
   * $\text{Discount Amount} = \max(0, \text{Listed Price} - \text{Current Price})$
   * $\text{Discount Pct} = \frac{\text{Discount Amount}}{\text{Listed Price}} \times 100$
   * $\text{Estimated Monthly Revenue} = \text{Clean Units Bought} \times \text{Clean Current Price}$
7. **Business Flags Creation** :
   * `is_best_seller_bool` : Detects category leadership badges.
   * `is_sponsored_bool` : Identifies paid search listings (Amazon Ads).
   * `quality_risk_flag` : Highlights high-velocity items ($\ge 50$ units/mo) with sub-par satisfaction ($< 3.5\bigstar$).
   * `high_demand_flag` : Flags high-velocity listings ($\ge 500$ units/mo).
8. **Deduplication & Export** : Deduplicating on unique product titles, resulting in **6,014 clean, unique products** exported to [`amazon_sales_cleaned.csv`](amazon_sales_cleaned.csv) and [`resultat.xlsx`](resultat.xlsx).

---

## 📊 Detailed Business Pages & Insights

---

### 💳 1. Pricing & Revenue Management (Finance / FP&A)
*Focus: Maximizing top-line revenue and protecting unit economics without eroding average selling price.*

![Pricing & Revenue](Screenshots/Screenshot%202026-08-18%20105323.png)

* **Key Metrics** :
  * **Monthly Gross Revenue** : **$431.96M**
  * **Average Discount Rate** : **9.71%**
  * **Full-Price Revenue Share** : **$214.10M** *(49.6% of total revenue)*
  * **Deep Discount Revenue ($\ge 25\%$)** : **$79.34M** *(18.4% of total revenue)*
* **Visualizations & Insights** :
  * **Price Elasticity Curve & Discount Sensitivity (Scatter Plot)** : Evaluates unit velocity against discount levels across 5 discount tiers.
  * **Discount Tier Breakdown: Revenue vs. Sales Volume & Average Selling Price (ASP)** :
    * Demonstrates **promotional cannibalization** : While discounts between 10-25% boost sales velocity, the Average Selling Price (ASP) drops sharply from **$220.09** (full price) down to **$150.83** (10-25%) and **$95.17** (25-50%).
  * **Dynamic Price Adjustment & Revenue Projection (What-If Parameter)** : Allows executive stakeholders to simulate catalogue revenue adjustments from $-25\%$ to $+25\%$ with real-time DAX recalculation.

---

### 🚀 2. Sales & Market Opportunities (Sales Ops / BDR)
*Focus: High-yield merchant targeting and organic market capture.*

![Sales & Market Opportunities](Screenshots/Screenshot%202026-08-18%20105249.png)

* **Key Metrics** :
  * **Number of Blue Ocean Targets** : **2,667 products** *(High demand $\ge 500$ units/mo with 0% advertising spend)*
  * **Addressable Organic Revenue** : **$325.32M**
  * **High Demand Sponsored Listings** : **64 products** ($9.8M revenue)
  * **High-Demand Paid Penetration** : **2.34%** *(97.66% of high-demand products sell organically)*
* **Visualizations & Insights** :
  * **Organic Product Matrix: Customer Rating vs. Sales Volume** : Identifies top-performing organic SKUs.
  * **Demand Channel Segmentation (Donut Chart)** : Quantifies the distribution of the catalogue between Blue Ocean (44.35%), Standard Organic (50.63%), Standard Sponsored (3.96%), and High Demand Sponsored (1.06%).
  * **Top Priority Vendor Prospecting Targets (Ranking Table)** : Utilizes a custom **Seller Attractiveness Lead Scoring Model** to rank acquisition targets:

$$\text{Attractiveness Score} = (\text{Monthly Units} \times 0.4) + (\text{Rating} \times 120) + (\min(\text{Reviews}, 50\,000) \times 0.005)$$

---

### 📣 3. Marketing & Customer Sentiment (Growth / SEO)
*Focus: Social proof compounding, keyword yield, and paid vs. organic acquisition.*

![Marketing & Customer Sentiment](Screenshots/Screenshot%202026-08-18%20105313.png)

* **Key Metrics** :
  * **Total Social Proof Volume** : **37.90M Reviews**
  * **Sponsored Revenue Share** : **2.66%** ($11.49M)
  * **Average Customer Rating** : **4.45 / 5.0 $\bigstar$**
  * **Category Leaders (Best Sellers)** : **160 Products**
* **Visualizations & Insights** :
  * **Amazon Flywheel Effect (Review Volume vs. Sales Velocity)** : Proves non-linear sales acceleration once a listing crosses the 1,000+ review threshold.
  * **Revenue Distribution by Customer Rating Tier** : Demonstrates that revenue concentrates in the 4.5–5.0$\bigstar$ ($252M) and 4.0–4.5$\bigstar$ ($162M) brackets.
  * **High-Yield Keywords in Product Titles (Word Cloud)** : NLP-driven visual audit highlighting high-converting search terms (`Wireless`, `Battery`, `Pack`, `Fast Charging`, `Waterproof`) for A9 listing optimization.
  * **Revenue Share: Organic vs. Sponsored (Pie Chart)** : 97.34% Organic vs. 2.66% Paid revenue split.

---

### 📦 4. Operations & Demand Planning (Supply Chain)
*Focus: Buffer stock forecasting, quality risk mitigation, and Buy Box stockout prevention.*

![Operations & Demand Planning](Screenshots/Screenshot%202026-08-18%20105302.png)

* **Key Metrics** :
  * **30-Day Buffer Stock** : **8.68M units** *(Monthly demand +10% safety margin)*
  * **60-Day Buffer Stock** : **16.97M units** *(2-month operational buffer)*
  * **Quality Risk Alerts** : **20 Products** *(Critical alert: $<3.5\bigstar$ with active velocity)*
  * **Estimated Return Cost Exposure** : **$242.84K** *(Calculated at 25% return rate on $971.36K at-risk revenue)*
  * **Stockout Risk (High-Demand Without Buy Box)** : **184 Listings**
* **Visualizations & Insights** :
  * **Inventory Buffer Forecast: 30, 60 & 90 Days** : Dynamic stock requirement forecasting grouped by velocity tiers (`Viral >1k`, `Strong 201-1k`, `Moderate 51-200`, `Low 1-50`).
  * **Quality Risk Watchlist & Return Exposure Table** : Actionable audit table displaying under-performing products for vendor review or delisting to safeguard customer satisfaction.

---

## 🧮 Core DAX Measures Reference

```dax
// 1. Total Estimated Revenue
Total_Est_Revenue = 
SUMX(
    amazon_sales_cleaned,
    amazon_sales_cleaned[clean_units_bought_last_month] * amazon_sales_cleaned[clean_current_price]
)

// 2. Average Discount Percentage
Avg_Discount_Pct = 
AVERAGE(amazon_sales_cleaned[discount_pct])

// 3. Blue Ocean Addressable Revenue
Blue_Ocean_Revenue = 
CALCULATE(
    [Total_Est_Revenue],
    amazon_sales_cleaned[high_demand_flag] = TRUE(),
    amazon_sales_cleaned[is_sponsored_bool] = FALSE()
)

// 4. Quality Risk Revenue & Return Cost
Quality_Risk_Revenue = 
CALCULATE(
    [Total_Est_Revenue],
    amazon_sales_cleaned[quality_risk_flag] = TRUE()
)

Est_Return_Cost = 
[Quality_Risk_Revenue] * 0.25

// 5. Dynamic What-If Simulated Revenue
Simulated_Revenue = 
[Total_Est_Revenue] 
    * (1 + [Price Adjustment Value] / 100) 
    * (1 + [Price Adjustment Value] / 100 * -1.2)
```

---

## 🚀 How to Run & Reproduce

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/amazon-sales-analytics-powerbi.git
cd amazon-sales-analytics-powerbi
```

### 2. Set Up Python Environment & Run ETL Pipeline
```bash
pip install -r requirements.txt
python import.py
```
*This processes the raw data, cleans invalid entries, removes duplicates, and exports `amazon_sales_cleaned.csv` and `resultat.xlsx`.*

### 3. Open Power BI Dashboard
* Launch **Power BI Desktop**.
* Open [`projet amazon.pbix`](projet%20amazon.pbix) to explore the data model, DAX measures, and visual interactions.
* Or open the **[Live Web Version](https://app.powerbi.com/view?r=eyJrIjoiM2Y1YTFlZTQtYjBiNy00OTE5LTg4ZDktMDNmOWE4MGU0Njg5IiwidCI6IjEyZDZjOWNhLWNmMzItNDRkMi04YmFlLWU2MTFjYmQ2OTQ1OCIsImMiOjl9&pageName=3dbf8841fe6ae7d8c8b0)** directly in your browser.

---

## 💼 Skills Demonstrated
* **Data Engineering & ETL** : Python, Pandas, Regular Expressions (Regex), Data Cleaning, Anomaly Handling.
* **Business Intelligence & Data Modeling** : Power BI Desktop, DAX, Star-Schema Design, What-If Parameters.
* **Domain Analytics** : Pricing Elasticity, Revenue Management, E-Commerce Demand Planning, Lead Scoring, Social Proof Flywheel.

---
© 2026 **Arnaud Nyssen** — *All rights reserved.*
