
import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Grocery Stock Analyzer",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 Grocery Stock & Unsold Product Analyzer")
st.write("Analyze grocery inventory, slow-moving products, expiry dates and damaged stock.")

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("products.csv")

    required_columns = [
        "Product", "Category", "Stock",
        "Units_Sold_7_Days", "Price",
        "Expiry_Date", "Damaged_Units"
    ]

    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {', '.join(missing)}")

    if df[required_columns].isnull().any().any():
        raise ValueError("Dataset contains empty required values.")

    numeric_columns = [
        "Stock", "Units_Sold_7_Days", "Price", "Damaged_Units"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(df[col], errors="raise")

    if (df[numeric_columns] < 0).any().any():
        raise ValueError("Negative values are not allowed.")

    if (df["Damaged_Units"] > df["Stock"]).any():
        raise ValueError("Damaged units cannot exceed total stock.")

    df["Expiry_Date"] = pd.to_datetime(
        df["Expiry_Date"], errors="coerce"
    )

    if df["Expiry_Date"].isnull().any():
        raise ValueError("Invalid expiry date found.")

    return df


try:
    df = load_data()
except Exception as e:
    st.error(f"Dataset error: {e}")
    st.stop()

# Calculate inventory information
today = pd.Timestamp(date.today())

df["Available_Stock"] = df["Stock"] - df["Damaged_Units"]
df["Average_Daily_Sales"] = df["Units_Sold_7_Days"] / 7

df["Days_of_Stock"] = (
    df["Available_Stock"] / df["Average_Daily_Sales"].replace(0, float("nan"))
)

df["Days_To_Expiry"] = (df["Expiry_Date"] - today).dt.days

df["Expiry_Status"] = df["Days_To_Expiry"].apply(
    lambda days: "Expired" if days < 0
    else "Expiring Soon" if days <= 7
    else "Safe"
)

df["Movement_Status"] = df["Units_Sold_7_Days"].apply(
    lambda sales: "Slow Moving" if sales < 15 else "Good Moving"
)

def get_recommendation(row):
    if row["Expiry_Status"] == "Expired":
        return "Expired Product"
    if row["Damaged_Units"] > 0:
        return "Check Damaged Stock"
    if row["Expiry_Status"] == "Expiring Soon":
        return "Sell Before Expiry"
    if row["Units_Sold_7_Days"] == 0:
        return "No Recent Sales"
    if row["Days_of_Stock"] > 30:
        return "Excess Stock"
    if row["Days_of_Stock"] < 7:
        return "Low Stock"
    return "Healthy Stock"

df["Recommendation"] = df.apply(get_recommendation, axis=1)

# Dashboard metrics
st.header("📊 Inventory Dashboard")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Products", len(df))
col2.metric("Total Stock", int(df["Stock"].sum()))
col3.metric("Slow Moving Products", int((df["Movement_Status"] == "Slow Moving").sum()))
col4.metric("Good Moving Products", int((df["Movement_Status"] == "Good Moving").sum()))

col5, col6, col7 = st.columns(3)

col5.metric("Expired Products", int((df["Expiry_Status"] == "Expired").sum()))
col6.metric("Expiring Soon", int((df["Expiry_Status"] == "Expiring Soon").sum()))
col7.metric("Damaged Units", int(df["Damaged_Units"].sum()))

st.divider()

# Search and filters
st.header("🔍 Search and Filter Products")

search = st.text_input("Search by product name")

categories = ["All"] + sorted(df["Category"].unique().tolist())
selected_category = st.selectbox("Select Category", categories)

filtered_df = df.copy()

if search:
    filtered_df = filtered_df[
        filtered_df["Product"].str.contains(search, case=False, na=False)
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

# Inventory table
st.subheader("📦 Product Inventory")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# Charts
st.header("📈 Inventory Analysis")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Stock by Category")
    stock_chart = df.groupby("Category")["Stock"].sum()
    st.bar_chart(stock_chart)

with chart_col2:
    st.subheader("Weekly Sales by Product")
    sales_chart = df.set_index("Product")["Units_Sold_7_Days"]
    st.bar_chart(sales_chart)

# Recommendations
st.header("💡 Smart Recommendations")

recommendation_counts = df["Recommendation"].value_counts()

st.bar_chart(recommendation_counts)

st.dataframe(
    df[[
        "Product",
        "Stock",
        "Available_Stock",
        "Damaged_Units",
        "Days_To_Expiry",
        "Expiry_Status",
        "Movement_Status",
        "Recommendation"
    ]],
    use_container_width=True,
    hide_index=True
)

# Expiry tracking
st.header("⏳ Expiry Tracking")

expired = df[df["Expiry_Status"] == "Expired"]
expiring = df[df["Expiry_Status"] == "Expiring Soon"]

st.subheader("Expired Products")
if expired.empty:
    st.success("No expired products found.")
else:
    st.error(f"{len(expired)} product(s) have expired.")
    st.dataframe(expired[["Product", "Stock", "Expiry_Date"]], hide_index=True)

st.subheader("Products Expiring Within 7 Days")
if expiring.empty:
    st.success("No products expiring within 7 days.")
else:
    st.warning(f"{len(expiring)} product(s) need attention.")
    st.dataframe(expiring[["Product", "Stock", "Expiry_Date", "Days_To_Expiry"]], hide_index=True)

# Damaged stock
st.header("📦 Damaged Stock Tracking")

damaged = df[df["Damaged_Units"] > 0]

if damaged.empty:
    st.success("No damaged stock recorded.")
else:
    st.warning(f"Total damaged units: {int(damaged['Damaged_Units'].sum())}")
    st.dataframe(
        damaged[["Product", "Stock", "Damaged_Units", "Available_Stock"]],
        hide_index=True
    )

# Download report
st.header("📥 Download Inventory Report")

report = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV Report",
    data=report,
    file_name="grocery_inventory_report.csv",
    mime="text/csv"
)

st.caption("Note: Recommendations are based on the inventory rules defined in this application.")
