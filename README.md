# 🛒 Flipkart Product Analytics

## Project Overview

An end-to-end e-commerce data analytics project that analyzes 100,000 unique product records across three datasets using Python, MySQL and Streamlit.

The project transforms raw CSV and JSON data into actionable business insights through data preprocessing, exploratory data analysis, SQL queries and an interactive dashboard.

## Objectives

- Analyze product and category distribution.
- Evaluate brand and seller performance.
- Understand pricing and discount patterns.
- Analyze customer ratings and reviews.
- Monitor product availability and inventory status.
- Develop an interactive business intelligence dashboard.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and transformation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| MySQL | Database management |
| SQLAlchemy | Database connectivity |
| Plotly | Interactive charts |
| Streamlit | Dashboard development |
| Jupyter Notebook | Exploratory data analysis |
| Git & GitHub | Version control |

## Dataset Overview

| Dataset | Records |
|---|---:|
| Category Catalog | 33,333 |
| Other Products | 33,334 |
| Seller Performance | 33,333 |
| **Total Unique Products** | **100,000** |

## Project Workflow

Raw Data → Data Cleaning → Data Transformation → Exploratory Data Analysis → MySQL Integration → SQL Business Analysis → Streamlit Dashboard

## Key Performance Indicators

| Metric | Value |
|---|---:|
| Total Products | 100,000 |
| Total Brands | 10 |
| Average Rating | 4.00 / 5 |
| Average Price | ₹59,947.43 |
| Average Discount | 40.80% |

Average metrics exclude missing values.

## Dashboard Features

- Interactive KPI cards
- Category and brand filters
- Dataset selection
- Pricing and discount analysis
- Seller performance analysis
- Inventory analysis
- Product search
- Filtered dataset download

## Dashboard Preview

### Overview
![Dashboard Overview](screenshots/01_dashboard_overview.png)

### Category and Brand Analysis
![Category Analysis](screenshots/02_category_brand_analysis.png)

### Pricing Analysis
![Pricing Analysis](screenshots/03_pricing_analysis.png)

### Seller Performance
![Seller Performance](screenshots/04_seller_performance.png)

### Inventory Analysis
![Inventory Analysis](screenshots/05_inventory_analysis.png)

### Product Explorer
![Product Explorer](screenshots/06_product_explorer.png)

## Installation and Execution

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a MySQL database named `flipkart_analytics`.

Create a `.env` file with the following configuration:

```text
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=flipkart_analytics
```

Place the source datasets in `data/raw/` and execute `Flipkart_Analysis.ipynb` to preprocess the datasets and populate the MySQL database.

Launch the dashboard:

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Data Limitations

- Some records contain missing pricing and rating information.
- The three datasets contain different product attributes.
- Missing numerical values are excluded from relevant average calculations.
- The dataset is used for educational analytics and does not represent verified live Flipkart inventory or sales.

## Conclusion

This project demonstrates an end-to-end data analytics workflow, combining Python-based data processing, SQL-based business analysis and interactive dashboard development to support data-driven decision-making.