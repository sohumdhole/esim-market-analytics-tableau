# 🌍 Global eSIM Market & Competitive Analysis Dashboard

**Live Dashboard:** [View on Tableau Public](https://public.tableau.com/app/profile/sohum.dhole/viz/Global-eSIM-Market-Analysis-Holafly/GlobaleSIMMarketCompetitiveAnalysis20202027)

A portfolio-grade data analytics project analysing the global eSIM travel market (2020–2027), built to demonstrate end-to-end data analysis, visualisation, and business insight generation skills.

---

## 📊 Project Overview

This project analyses the rapidly growing travel eSIM industry through four interconnected analytical lenses:

1. **Market Penetration by Region** — Where is eSIM adoption highest and growing fastest?
2. **Roaming Growth Trends** — How is eSIM data usage overtaking traditional roaming (2020–2027)?
3. **Competitive Pricing Benchmark** — How do Holafly, Airalo, and Nomad compare on cost-per-day across 7 key destinations?
4. **Customer Segmentation** — Which traveller types drive the most data demand and which plan type do they prefer?

---

## 🛠️ Tools & Technologies

| Tool | Purpose |
|------|---------|
| Python (Pandas, NumPy) | Synthetic data generation |
| Tableau Public | Interactive dashboard development |
| SQL (conceptual) | Data modelling & transformation logic |
| GitHub | Version control & project documentation |

---

## 📁 Project Structure

```
esim-market-analytics-tableau/
│
├── data/
│   ├── roaming_usage_trends.csv        # Global eSIM vs traditional roaming (2020–2027)
│   ├── market_share_by_region.csv      # Regional market size, penetration & YoY growth
│   ├── esim_pricing_analysis.csv       # Provider pricing across 7 destinations & 4 durations
│   └── esim_customer_segments.csv      # 5,000 synthetic customer records with segments
│
├── src/
│   └── data_generator.py               # Python script to reproduce all 4 datasets
│
├── docs/
│   └── Tableau_Dashboard_Build_Guide.md # Step-by-step guide to rebuild dashboard in Tableau
│
└── README.md
```

---

## 📈 Dashboard Views

### 1. Market Map (Treemap)
Visualises regional market size (USD millions) and eSIM penetration rate. Europe leads on penetration (45.2%) while North America leads on market size ($1.85B). APAC shows the fastest YoY growth at 41.5%.

### 2. Growth Trends (Line Chart)
Tracks the divergence between traditional roaming data (stagnating) and eSIM roaming data (exponential growth from 2022). Filterable by region to show localised trends.

### 3. Pricing Benchmark (Scatter Plot)
Compares cost-per-day USD across Holafly (Unlimited), Airalo (Fixed-Data), and Nomad (Mixed) for 7 destinations. Reveals that Holafly's unlimited model becomes cost-competitive on longer trips despite higher upfront pricing.

### 4. Customer Segmentation (Dual Bar Chart)
Breaks down 5,000 traveller records by type, data usage, trip duration, and preferred plan type. Key insight: Backpackers and long-holiday travellers overwhelmingly prefer Unlimited plans — Holafly's core market.

---

## 🔍 Key Business Insights

- **Europe is the sweet spot** — Highest eSIM penetration (45.2%) with strong YoY growth (28.4%), making it the most viable market for Holafly's expansion strategy
- **eSIM data is on track to overtake traditional roaming by 2025** across all regions
- **Holafly's unlimited model wins on longer trips** — cost-per-day drops below fixed-data competitors beyond 10-day plans
- **Backpackers and Digital Nomads** represent the highest data demand segment and show near-exclusive preference for unlimited plans

---

## 🚀 How to Reproduce

### Step 1 — Generate the data
```bash
pip install pandas numpy
python src/data_generator.py
```
This generates all 4 CSV files in the `data/` folder.

### Step 2 — Build the dashboard
Follow the step-by-step guide in `docs/Tableau_Dashboard_Build_Guide.md` to import the CSVs into Tableau Public and rebuild all 4 views.

### Step 3 — Publish
File → Save to Tableau Public As → publish to your profile.

---

## 👤 Author

**Sohum Vivek Dhole**
MSc Business Analytics (1:1 First Class Honours) — Dublin Business School

- 🔗 [LinkedIn](https://linkedin.com/in/sohum-dhole)
- 💻 [GitHub](https://github.com/sohumdhole)
- 📊 [Tableau Public Profile](https://public.tableau.com/app/profile/sohum.dhole)
- 🌐 [Portfolio](https://sohum-dhole-wrxpuuu.gamma.site/)
