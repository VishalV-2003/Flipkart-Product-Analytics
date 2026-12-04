
import os
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

# Page configuration
st.set_page_config(
    page_title="Flipkart Product Analytics",
    page_icon="🛒",
    layout="wide"
)

# Database configuration
load_dotenv(Path(__file__).parent / ".env")

@st.cache_resource
def get_engine():
    return create_engine(
        URL.create(
            drivername="mysql+pymysql",
            username=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST", "127.0.0.1"),
            port=int(os.getenv("DB_PORT", "3306")),
            database=os.getenv(
                "DB_NAME", "flipkart_analytics"
            )
        ),
        pool_pre_ping=True
    )

# Load and combine datasets
@st.cache_data(ttl=600)
def load_data():
    engine = get_engine()

    tables = {
        "products": "Other Products",
        "category_catalog": "Category Catalog",
        "seller_performance": "Seller Performance"
    }

    frames = []

    for table, source in tables.items():
        df = pd.read_sql_table(table, engine)

        if "num_reviews" in df.columns:
            df = df.rename(
                columns={"num_reviews": "review_count"}
            )

        df["dataset"] = source
        frames.append(df)

    data = pd.concat(
        frames, ignore_index=True, sort=False
    )

    numeric_columns = [
        "retail_price", "discount_price",
        "discount_percentage", "discount_amount",
        "rating", "review_count"
    ]

    for col in numeric_columns:
        if col not in data.columns:
            data[col] = float("nan")

        data[col] = pd.to_numeric(
            data[col], errors="coerce"
        )

    for col in [
        "category", "sub_category", "brand",
        "seller_name", "stock_status", "product_name"
    ]:
        if col not in data.columns:
            data[col] = "Not Available"

        data[col] = data[col].fillna("Not Available")

    return data


# Dashboard header
st.title("🛒 Flipkart Product Analytics")
st.caption(
    "E-Commerce Business Intelligence Dashboard | "
    "Python • MySQL • Streamlit"
)

try:
    df = load_data()
except Exception as e:
    st.error(f"Database connection failed: {e}")
    st.stop()

st.success(
    f"MySQL Connected | "
    f"{df['product_id'].nunique():,} unique product IDs"
)

# Sidebar filters
st.sidebar.header("Dashboard Filters")

sources = st.sidebar.multiselect(
    "Select Dataset",
    sorted(df["dataset"].unique()),
    default=sorted(df["dataset"].unique())
)

categories = st.sidebar.multiselect(
    "Select Category",
    sorted(df["category"].unique())
)

brands = st.sidebar.multiselect(
    "Select Brand",
    sorted(df["brand"].unique())
)

stock = st.sidebar.multiselect(
    "Stock Status",
    sorted(df["stock_status"].unique())
)

search = st.sidebar.text_input("Search Product")

filtered = df[df["dataset"].isin(sources)].copy()

if categories:
    filtered = filtered[
        filtered["category"].isin(categories)
    ]

if brands:
    filtered = filtered[
        filtered["brand"].isin(brands)
    ]

if stock:
    filtered = filtered[
        filtered["stock_status"].isin(stock)
    ]

if search:
    filtered = filtered[
        filtered["product_name"].str.contains(
            search, case=False, na=False, regex=False
        )
    ]

if filtered.empty:
    st.warning("No products match the selected filters.")
    st.stop()


# KPI cards
def format_metric(value, prefix="", suffix=""):
    if pd.isna(value):
        return "N/A"
    return f"{prefix}{value:,.2f}{suffix}"


st.subheader("Key Performance Indicators")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric(
    "Total Products",
    f"{filtered['product_id'].nunique():,}"
)

c2.metric(
    "Total Brands",
    filtered.loc[
        filtered["brand"] != "Not Available", "brand"
    ].nunique()
)

c3.metric(
    "Average Rating",
    format_metric(filtered["rating"].mean())
)

c4.metric(
    "Average Price",
    format_metric(
        filtered["discount_price"].mean(), prefix="₹"
    )
)

c5.metric(
    "Average Discount",
    format_metric(
        filtered["discount_percentage"].mean(),
        suffix="%"
    )
)

st.caption(
    "Average values exclude missing data. "
    "Unavailable fields are not treated as zero."
)

st.divider()

# Dashboard tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Overview",
    "Pricing Analysis",
    "Seller Performance",
    "Inventory",
    "Product Explorer"
])

# TAB 1: Overview
with tab1:
    left, right = st.columns(2)

    with left:
        category_data = (
            filtered["category"]
            .value_counts()
            .reset_index()
        )
        category_data.columns = [
            "Category", "Products"
        ]

        fig = px.bar(
            category_data,
            x="Category",
            y="Products",
            color="Category",
            title="Category Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        brand_data = (
            filtered.loc[
                filtered["brand"] != "Not Available",
                "brand"
            ]
            .value_counts()
            .head(10)
            .reset_index()
        )
        brand_data.columns = ["Brand", "Products"]

        fig = px.bar(
            brand_data,
            x="Products",
            y="Brand",
            orientation="h",
            color="Products",
            title="Top 10 Brands by Product Count"
        )
        fig.update_layout(
            yaxis={"categoryorder": "total ascending"}
        )
        st.plotly_chart(fig, use_container_width=True)

    fig = px.histogram(
        filtered.dropna(subset=["rating"]),
        x="rating",
        nbins=20,
        title="Product Rating Distribution",
        color_discrete_sequence=["#2874F0"]
    )
    st.plotly_chart(fig, use_container_width=True)


# TAB 2: Pricing Analysis
with tab2:
    price_data = filtered.dropna(
        subset=["discount_price"]
    )

    if price_data.empty:
        st.info("Pricing information is unavailable.")
    else:
        left, right = st.columns(2)

        with left:
            fig = px.histogram(
                price_data,
                x="discount_price",
                nbins=40,
                title="Selling Price Distribution"
            )
            st.plotly_chart(
                fig, use_container_width=True
            )

        with right:
            discount_data = (
                price_data.groupby("category")[
                    "discount_percentage"
                ]
                .mean()
                .reset_index()
                .dropna()
            )

            fig = px.bar(
                discount_data,
                x="category",
                y="discount_percentage",
                color="category",
                title="Average Discount by Category"
            )
            st.plotly_chart(
                fig, use_container_width=True
            )

        scatter_data = price_data.dropna(
            subset=["rating"]
        )

        fig = px.scatter(
            scatter_data.sample(
                min(5000, len(scatter_data)),
                random_state=42
            ),
            x="discount_price",
            y="rating",
            color="category",
            title="Price vs Rating (Sample)"
        )
        st.plotly_chart(
            fig, use_container_width=True
        )


# TAB 3: Seller Performance
with tab3:
    seller_data = filtered[
        filtered["seller_name"] != "Not Available"
    ]

    if seller_data.empty:
        st.info("Seller information is unavailable.")
    else:
        summary = seller_data.groupby(
            "seller_name"
        ).agg(
            total_products=("product_id", "nunique"),
            average_rating=("rating", "mean"),
            total_reviews=("review_count", "sum")
        ).reset_index()

        summary = summary.sort_values(
            "total_products", ascending=False
        )

        fig = px.bar(
            summary.head(15),
            x="seller_name",
            y="total_products",
            color="average_rating",
            title="Top Sellers by Product Count"
        )
        st.plotly_chart(
            fig, use_container_width=True
        )

        st.dataframe(
            summary.round(2),
            use_container_width=True,
            hide_index=True
        )


# TAB 4: Inventory
with tab4:
    inventory = filtered[
        filtered["stock_status"] != "Not Available"
    ]

    if inventory.empty:
        st.info("Stock information is unavailable.")
    else:
        stock_data = (
            inventory["stock_status"]
            .value_counts()
            .reset_index()
        )
        stock_data.columns = [
            "Stock Status", "Products"
        ]

        fig = px.pie(
            stock_data,
            names="Stock Status",
            values="Products",
            hole=0.45,
            title="Inventory Availability",
            color="Stock Status",
            color_discrete_map={
                "In Stock": "#16a34a",
                "Limited Stock": "#eab308",
                "Out of Stock": "#dc2626"
            }
        )
        st.plotly_chart(
            fig, use_container_width=True
        )

        st.caption(
            f"Stock information available for "
            f"{len(inventory):,} filtered records."
        )

        st.dataframe(
            stock_data,
            use_container_width=True,
            hide_index=True
        )


# TAB 5: Product Explorer
with tab5:
    st.subheader("Product Explorer")

    display_columns = [
        "product_id", "product_name",
        "category", "brand", "discount_price",
        "rating", "review_count",
        "seller_name", "stock_status", "dataset"
    ]

    st.write(
        f"Showing up to 1,000 of "
        f"{len(filtered):,} matching records"
    )

    st.dataframe(
        filtered[display_columns].head(1000),
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="Download Filtered Dataset",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="flipkart_filtered_products.csv",
        mime="text/csv"
    )

st.divider()
st.caption(
    "Flipkart Product Analytics | "
    "Data Analytics Portfolio Project"
)
