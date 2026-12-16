
import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Grocery Stock Analyzer",
    page_icon="🛒",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}
.block-container {
    padding-top: 2rem;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------

df = pd.read_csv("products.csv")

# Validate product data
required_columns = [
    "Product",
    "Category",
    "Stock",
    "Units_Sold_7_Days",
    "Price"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()

if df[required_columns].isnull().any().any():
    st.error("Some required product fields are missing.")
    st.stop()

if (df[["Stock", "Units_Sold_7_Days", "Price"]] < 0).any().any():
    st.error("Stock, sales and price cannot be negative.")
    st.stop()


df["Average_Daily_Sales"] = df["Units_Sold_7_Days"] / 7

df["Days_of_Stock"] = (
    df["Stock"] /
    df["Average_Daily_Sales"].replace(0, float("nan"))
)

df["Status"] = df["Units_Sold_7_Days"].apply(
    lambda sales: "Slow Moving" if sales < 15 else "Good Moving"
)

# ---------------- RECOMMENDATION LOGIC ----------------

def get_recommendation(row):

    if row["Units_Sold_7_Days"] == 0:
        return "No Recent Sales"

    elif row["Days_of_Stock"] > 30:
        return "Excess Stock"

    elif row["Days_of_Stock"] < 7:
        return "Low Stock"

    else:
        return "Healthy Stock"


df["Recommendation"] = df.apply(
    get_recommendation,
    axis=1
)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🛒 Grocery Analyzer")
st.sidebar.write("Inventory Management System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Product Inventory",
        "Smart Recommendations",
        "Download Report"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Grocery Stock Analyzer | Version 2.0")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("📊 Inventory Dashboard")
    st.write("Monitor grocery stock and product sales.")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Products", len(df))
    col2.metric("Total Stock", int(df["Stock"].sum()))
    col3.metric(
        "Slow Moving Products",
        int((df["Status"] == "Slow Moving").sum())
    )

    st.divider()

    st.subheader("📈 Stock Overview")

    chart_data = df.set_index("Product")[["Stock"]]
    st.bar_chart(chart_data)

    st.subheader("📦 Category Overview")

    category_data = df.groupby("Category")["Stock"].sum()
    st.bar_chart(category_data)

# ---------------- PRODUCT INVENTORY ----------------

elif page == "Product Inventory":

    st.title("📦 Product Inventory")
    st.write("Search and filter grocery products.")

    col1, col2 = st.columns(2)

    with col1:
        category = st.selectbox(
            "Select Category",
            ["All"] + sorted(df["Category"].unique().tolist())
        )

    with col2:
        search = st.text_input("Search Product")

    filtered_df = df.copy()

    if category != "All":
        filtered_df = filtered_df[
            filtered_df["Category"] == category
        ]

    if search:
        filtered_df = filtered_df[
            filtered_df["Product"].str.contains(
                search, case=False, na=False
            )
        ]

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(f"Showing {len(filtered_df)} products")

# ---------------- SMART RECOMMENDATIONS ----------------

elif page == "Smart Recommendations":

    st.title("🧠 Smart Inventory Recommendations")
    st.write("Identify products that require inventory attention.")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "No Recent Sales",
        int((df["Recommendation"] == "No Recent Sales").sum())
    )

    col2.metric(
        "Excess Stock",
        int((df["Recommendation"] == "Excess Stock").sum())
    )

    col3.metric(
        "Low Stock",
        int((df["Recommendation"] == "Low Stock").sum())
    )

    col4.metric(
        "Healthy Stock",
        int((df["Recommendation"] == "Healthy Stock").sum())
    )

    st.divider()

    st.subheader("📋 Recommended Actions")

    st.dataframe(
        df[
            [
                "Product",
                "Stock",
                "Units_Sold_7_Days",
                "Days_of_Stock",
                "Recommendation"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

# ---------------- DOWNLOAD REPORT ----------------

elif page == "Download Report":

    st.title("📥 Download Inventory Report")
    st.write("Export your inventory analysis for future reference.")

    report = df[
        [
            "Product",
            "Category",
            "Stock",
            "Units_Sold_7_Days",
            "Average_Daily_Sales",
            "Days_of_Stock",
            "Status",
            "Recommendation"
        ]
    ]

    csv_data = report.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download CSV Report",
        data=csv_data,
        file_name="grocery_inventory_report.csv",
        mime="text/csv"
    )

    st.subheader("Report Preview")
    st.dataframe(report, use_container_width=True, hide_index=True)
