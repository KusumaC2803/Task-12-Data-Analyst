import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

#Page configuration
st.set_page_config(
    page_title="Executive Dashboard",
    page_icon="📊",
    layout="wide"
)

#Dashboard title
st.title("📊 Executive Dashboard")
st.write("This dashboard shows important business metrics using the Sample Superstore dataset.")

#Load dataset
df = pd.read_csv("data/SampleSuperstore.csv")

#Convert Order Date to datetime
df["Order Date"] = pd.to_datetime(df["Order Date"])

#Data Validation
if df.isnull().sum().sum() > 0:
    st.warning("Dataset contains missing values.")

#Show Last updated time
st.caption(f"Last Updated: {datetime.now().strftime('%d %B %Y, %I:%M %p')}")

#Sidebar Filters
st.sidebar.header("Filters")
st.sidebar.write("Use these filters to explore the dashboard.")
region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)
category = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)
segment = st.sidebar.multiselect(
    "Select Segment",
    options=df["Segment"].unique(),
    default=df["Segment"].unique()
)

#Filter Data
filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category)) &
    (df["Segment"].isin(segment))
]

#Handle Empty Filter
if filtered_df.empty:
    st.warning("No data available for the selected filters:")
    st.stop()

#Calculate KPIs
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
average_sales = filtered_df["Sales"].mean()

#KPI cards
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("💰 Total Sales", f"${total_sales:,.2f}")
with col2:
    st.metric("📈 Total Profit", f"${total_profit:,.2f}")    
with col3:
    st.metric("📦 Total Orders", total_orders)
with col4:
    st.metric("🛒 Average Sales", f"${average_sales:,.2f}")
st.markdown("---")
col1, col2 = st.columns(2)

#Sales by Category
category_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()
fig1 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    title="Sales by Category",
    color="Category"
)
col1.plotly_chart(fig1, use_container_width=True)

#Profit by Region
region_profit = filtered_df.groupby("Region")["Profit"].sum().reset_index()
fig2 = px.pie(
    region_profit,
    names="Region",
    values="Profit",
    title="Profit by Region"
)
col2.plotly_chart(fig2, use_container_width=True)

#Monthly Sales Trend
monthly_sales = filtered_df.copy()
monthly_sales["Month"] = monthly_sales["Order Date"].dt.to_period("M").astype(str)
monthly_sales = (
    monthly_sales.groupby("Month")["Sales"]
    .sum()
    .reset_index()
)
fig3 = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    title="Monthly Sales Trend",
    markers=True
)
st.plotly_chart(fig3, use_container_width=True)

#Top 10 Products
top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)
fig4 = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Top 10 Products by Sales",
    color="Sales"
)
st.plotly_chart(fig4, use_container_width=True)

#Dataset Preview
st.markdown("---")
if st.checkbox("Show Dataset"):
    st.dataframe(filtered_df)

#Footer
st.markdown("---")
st.caption("Executive Dashboard | Built using Streamlit and Sample Superstore Dataset")