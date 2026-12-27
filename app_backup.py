
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Zippto Night Owl",
    page_icon="🌙",
    layout="wide"
)
# Load External CSS

with open("style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ---------------- DATA ----------------

df = pd.read_csv("data/final_results.csv")

orders = pd.read_csv("data/orders_analysis_ready.csv")

orders["created_at"] = pd.to_datetime(orders["created_at"])

# Keep only delivered orders
orders = orders[
    orders["status"] == "DELIVERED"
].copy()

performance = pd.DataFrame({
    "Category": ["Night", "Day"],
    "Average GMV": [475.08, 575.30],
    "On-time Delivery (%)": [80.31, 66.58],
    "Contribution Margin": [-22.78, 97.17],
    "Refund Rate (%)": [2.72, 1.81]
})

city_data = pd.DataFrame({
    "City": ["Hyderabad", "Gurugram", "Mumbai", "Bengaluru"],
    "Margin per Night Order": [-53.96, -52.41, -10.43, -2.68],
    "Night Orders": [5061, 5239, 8973, 10070]
})

experiment = pd.DataFrame({
    "Group": ["Control", "Free Delivery"],
    "Orders per User": [0.6501, 0.7467]
})

# ---------------- SIDEBAR FILTERS ----------------

st.sidebar.title("🌙 Dashboard Controls")

selected_cities = st.sidebar.multiselect(
    "Select Cities",
    options=sorted(orders["city"].dropna().unique()),
    default=sorted(orders["city"].dropna().unique())
)

period = st.sidebar.selectbox(
    "Select Order Period",
    ["All", "Night", "Day"]
)

min_date = orders["created_at"].min().date()
max_date = orders["created_at"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

selected_metric = st.sidebar.selectbox(
    "Select Performance Metric",
    [
        "Order Count",
        "Average GMV",
        "On-time Delivery (%)"
    ]
)

# ---------------- APPLY FILTERS ----------------

filtered_orders = orders[
    orders["city"].isin(selected_cities)
].copy()

if period == "Night":
    filtered_orders = filtered_orders[
        filtered_orders["is_night"] == True
    ]

elif period == "Day":
    filtered_orders = filtered_orders[
        filtered_orders["is_night"] == False
    ]

if len(date_range) == 2:
    start_date, end_date = date_range

    filtered_orders = filtered_orders[
        (filtered_orders["created_at"].dt.date >= start_date) &
        (filtered_orders["created_at"].dt.date <= end_date)
    ]

# ---------------- DYNAMIC KPI CARDS ----------------

st.header("📌 Business Overview")

total_orders = len(filtered_orders)

night_orders = filtered_orders[
    filtered_orders["is_night"] == True
]

night_share = (
    len(night_orders) / total_orders * 100
    if total_orders > 0 else 0
)

avg_gmv = (
    filtered_orders["gmv"].mean()
    if total_orders > 0 else 0
)

on_time_orders = filtered_orders[
    filtered_orders["delivered_minutes"].notna() &
    (filtered_orders["delivered_minutes"] <=
     filtered_orders["promised_minutes"])
]

on_time_rate = (
    len(on_time_orders) / total_orders * 100
    if total_orders > 0 else 0
)

# Main KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Orders", f"{total_orders:,}")
col2.metric("Night Orders", f"{len(night_orders):,}")
col3.metric("Night Order Share", f"{night_share:.2f}%")
col4.metric("Overall Average GMV", f"₹{avg_gmv:.2f}")

# Night and Day Average GMV
night_avg_gmv = (
    night_orders["gmv"].mean()
    if len(night_orders) > 0 else 0
)

day_orders = filtered_orders[
    filtered_orders["is_night"] == False
]

day_avg_gmv = (
    day_orders["gmv"].mean()
    if len(day_orders) > 0 else 0
)

col1, col2, col3 = st.columns(3)

col1.metric("🌙 Night Average GMV", f"₹{night_avg_gmv:.2f}")
col2.metric("☀️ Day Average GMV", f"₹{day_avg_gmv:.2f}")
col3.metric("On-time Delivery Rate", f"{on_time_rate:.2f}%")

night_avg_gmv = (
    night_orders["gmv"].mean()
    if len(night_orders) > 0 else 0
)

day_orders = filtered_orders[
    filtered_orders["is_night"] == False
]

day_avg_gmv = (
    day_orders["gmv"].mean()
    if len(day_orders) > 0 else 0
)

col1, col2 = st.columns(2)

col1.metric("🌙 Night Average GMV", f"₹{night_avg_gmv:.2f}")
col2.metric("☀️ Day Average GMV", f"₹{day_avg_gmv:.2f}")

st.metric("On-time Delivery Rate", f"{on_time_rate:.2f}%")
st.divider()


# ---------------- NIGHT VS DAY ----------------

st.header("📊 Night vs Day Performance")

performance_dynamic = filtered_orders.groupby(
    "is_night"
).agg(
    Order_Count=("order_id", "count"),
    Average_GMV=("gmv", "mean"),
    On_Time_Orders=(
        "delivered_minutes",
        lambda x: (
            x.notna() &
            (x <= filtered_orders.loc[x.index, "promised_minutes"])
        ).sum()
    )
).reset_index()

performance_dynamic["Category"] = performance_dynamic[
    "is_night"
].map({True: "Night", False: "Day"})

performance_dynamic["On-time Delivery (%)"] = (
    performance_dynamic["On_Time_Orders"] /
    performance_dynamic["Order_Count"] * 100
)

performance_dynamic["Order Count"] = performance_dynamic["Order_Count"]
performance_dynamic["Average GMV"] = performance_dynamic["Average_GMV"]

if selected_metric == "Order Count":
    chart_column = "Order Count"
elif selected_metric == "Average GMV":
    chart_column = "Average GMV"
else:
    chart_column = "On-time Delivery (%)"

if not performance_dynamic.empty:

    fig = px.bar(
        performance_dynamic,
        x="Category",
        y=chart_column,
        color="Category",
        text_auto=".2f",
        title=f"Night vs Day: {selected_metric}"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        performance_dynamic[
            ["Category", "Order Count", "Average GMV",
             "On-time Delivery (%)"]
        ],
        hide_index=True,
        use_container_width=True
    )
else:
    st.info("No orders found for selected filters.")

st.divider()


# ---------------- DYNAMIC CITY ANALYSIS ----------------

st.header("🏙️ City-wise Night Profitability")

# Night launch date
launch_date = pd.Timestamp("2026-09-28")

# Selected date range
start_date, end_date = date_range

analysis_start = max(
    pd.Timestamp(start_date),
    launch_date
)

analysis_end = pd.Timestamp(end_date)

# Count calendar nights since launch
if analysis_end >= analysis_start:
    calendar_nights = len(
        pd.date_range(
            start=analysis_start,
            end=analysis_end,
            freq="D"
        )
    )
else:
    calendar_nights = 0

# Night orders for selected cities and dates
city_night_orders = orders[
    (orders["city"].isin(selected_cities)) &
    (orders["is_night"] == True) &
    (orders["created_at"] >= analysis_start) &
    (orders["created_at"] <= analysis_end)
].copy()

if not city_night_orders.empty and calendar_nights > 0:

    # Revenue after discounts
    city_night_orders["Net Revenue"] = (
        0.22 * (
            city_night_orders["gmv"] -
            city_night_orders["discount"]
        ) +
        city_night_orders["delivery_fee"]
    )

    # Night operating costs
    city_night_orders["Order Cost"] = 58 + 7

    city_night_orders["Contribution Before Store Cost"] = (
        city_night_orders["Net Revenue"] -
        city_night_orders["Order Cost"]
    )

    # Calculate city-wise contribution
    filtered_city_data = (
        city_night_orders.groupby("city")
        .agg(
            Night_Orders=("order_id", "count"),
            Contribution_Before_Store_Cost=(
                "Contribution Before Store Cost", "sum"
            )
        )
        .reset_index()
    )

    # Four night-enabled stores per city
    filtered_city_data["Store Cost"] = (
        4 * 2300 * calendar_nights
    )

    filtered_city_data["Total Contribution"] = (
        filtered_city_data["Contribution_Before_Store_Cost"] -
        filtered_city_data["Store Cost"]
    )

    filtered_city_data["Margin per Night Order"] = (
        filtered_city_data["Total Contribution"] /
        filtered_city_data["Night_Orders"]
    )

    filtered_city_data = filtered_city_data.rename(
        columns={
            "city": "City",
            "Night_Orders": "Night Orders"
        }
    )

    fig = px.bar(
        filtered_city_data.sort_values(
            "Margin per Night Order"
        ),
        x="City",
        y="Margin per Night Order",
        color="Margin per Night Order",
        color_continuous_scale="RdYlGn",
        text_auto=".2f",
        hover_data=["Night Orders", "Total Contribution"],
        title="Dynamic City-wise Night Contribution Margin"
    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="white"
    )

   
    st.plotly_chart(fig, use_container_width=True)
        # City Profitability Heatmap
    st.subheader("🔥 City Profitability Heatmap")

    heatmap_fig = px.imshow(
        [filtered_city_data["Margin per Night Order"].tolist()],
        x=filtered_city_data["City"].tolist(),
        y=["Margin per Night Order"],
        color_continuous_scale="RdYlGn",
        text_auto=".2f",
        aspect="auto",
        title="Profit / Loss per Night Order by City"
    )

    st.plotly_chart(
        heatmap_fig,
        use_container_width=True
    )


    st.subheader("City Details")

    st.dataframe(
        filtered_city_data,
        hide_index=True,
        use_container_width=True
    )

    worst_city = filtered_city_data.loc[
        filtered_city_data["Margin per Night Order"].idxmin()
    ]

    st.warning(
        f"Most loss-making selected city: "
        f"{worst_city['City']} "
        f"(₹{abs(worst_city['Margin per Night Order']):.2f} loss/order)"
    )

else:
    filtered_city_data = pd.DataFrame()
    st.info("No night orders found for the selected cities and dates.")

st.divider()



# ---------------- DYNAMIC CUSTOMER BEHAVIOUR ----------------

st.header("👥 Customer Behaviour")

# Separate night and day orders
customer_night_orders = filtered_orders[
    filtered_orders["is_night"] == True
]

customer_day_orders = filtered_orders[
    filtered_orders["is_night"] == False
]

# Night repeat rate
night_customer_counts = (
    customer_night_orders.groupby("customer_id")
    .size()
)

total_night_customers = len(night_customer_counts)

repeat_night_customers = (
    night_customer_counts >= 2
).sum()

night_repeat_rate = (
    repeat_night_customers / total_night_customers * 100
    if total_night_customers > 0 else 0
)

# Night on-time delivery
night_on_time = (
    customer_night_orders["delivered_minutes"].notna() &
    (
        customer_night_orders["delivered_minutes"] <=
        customer_night_orders["promised_minutes"]
    )
)

night_on_time_rate = (
    night_on_time.sum() / len(customer_night_orders) * 100
    if len(customer_night_orders) > 0 else 0
)

# Day on-time delivery
day_on_time = (
    customer_day_orders["delivered_minutes"].notna() &
    (
        customer_day_orders["delivered_minutes"] <=
        customer_day_orders["promised_minutes"]
    )
)

day_on_time_rate = (
    day_on_time.sum() / len(customer_day_orders) * 100
    if len(customer_day_orders) > 0 else 0
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Night Repeat Rate",
    f"{night_repeat_rate:.2f}%"
)

col2.metric(
    "Night On-time Delivery",
    f"{night_on_time_rate:.2f}%"
)

col3.metric(
    "Day On-time Delivery",
    f"{day_on_time_rate:.2f}%"
)

st.caption(
    "Metrics update according to selected city, date and period filters."
)

st.divider()


# ---------------- HOUR-WISE NIGHT ANALYSIS ----------------

st.header("🌙 Hour-wise Night Order Analysis")

# Apply selected city and date filters
hourly_data = orders[
    (orders["city"].isin(selected_cities)) &
    (orders["is_night"] == True)
].copy()

if len(date_range) == 2:
    start_date, end_date = date_range

    hourly_data = hourly_data[
        (hourly_data["created_at"].dt.date >= start_date) &
        (hourly_data["created_at"].dt.date <= end_date)
    ]

if not hourly_data.empty:

    hourly_data["Hour"] = (
        hourly_data["created_at"].dt.hour
    )

    hourly_summary = (
        hourly_data.groupby("Hour")
        .agg(
            Total_Orders=("order_id", "count"),
            Average_GMV=("gmv", "mean")
        )
        .reset_index()
    )

    hourly_summary["Hour Label"] = (
        hourly_summary["Hour"].astype(str) + ":00"
    )

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            hourly_summary,
            x="Hour Label",
            y="Total_Orders",
            text_auto=True,
            color="Total_Orders",
            color_continuous_scale="Blues",
            title="Night Orders by Hour"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.line(
            hourly_summary,
            x="Hour Label",
            y="Average_GMV",
            markers=True,
            text="Average_GMV",
            title="Average GMV by Night Hour"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        hourly_summary,
        hide_index=True,
        use_container_width=True
    )

else:
    st.info("No night orders found for selected filters.")

st.divider()




# ---------------- INTERACTIVE DATE-WISE ORDER TREND ----------------

st.header("📈 Date-wise Order Trend")

trend_data = filtered_orders.copy()

trend_data["Date"] = trend_data["created_at"].dt.date

trend_data["Order Type"] = trend_data["is_night"].map({
    True: "Night",
    False: "Day"
})

daily_orders = (
    trend_data.groupby(["Date", "Order Type"])
    .size()
    .reset_index(name="Total Orders")
)

if not daily_orders.empty:

    fig = px.line(
        daily_orders,
        x="Date",
        y="Total Orders",
        color="Order Type",
        markers=True,
        title="Daily Night vs Day Orders",
        color_discrete_map={
            "Night": "#38BDF8",
            "Day": "#A78BFA"
        },
        hover_data=["Total Orders"]
    )

    fig.update_layout(
        hovermode="x unified",
        xaxis_title="Order Date",
        yaxis_title="Number of Orders",
        legend_title="Order Category"
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No order data available for selected filters.")

st.divider()


# ---------------- NIGHT VS DAY DISTRIBUTION ----------------

st.header("🌙 Night vs Day Order Distribution")

distribution = (
    filtered_orders["is_night"]
    .map({True: "Night", False: "Day"})
    .value_counts()
    .reset_index()
)

distribution.columns = ["Order Type", "Total Orders"]

fig = px.pie(
    distribution,
    names="Order Type",
    values="Total Orders",
    hole=0.4,
    title="Night vs Day Orders"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# ---------------- ORDER DETAILS ----------------

st.header("📦 Filtered Order Details")

st.write(
    f"Showing **{len(filtered_orders):,} orders** "
    "based on your selected filters."
)

# Search order ID
search_order = st.text_input(
    "🔍 Search by Order ID",
    placeholder="Enter Order ID..."
)

display_orders = filtered_orders.copy()

if search_order:
    display_orders = display_orders[
        display_orders["order_id"].astype(str).str.contains(
            search_order,
            case=False,
            na=False
        )
    ]

# Select columns to display
order_columns = [
    "order_id",
    "customer_id",
    "city",
    "created_at",
    "gmv",
    "discount",
    "delivery_fee",
    "delivered_minutes",
    "promised_minutes"
]

st.dataframe(
    display_orders[order_columns],
    use_container_width=True,
    hide_index=True
)

# Download filtered orders
st.download_button(
    label="⬇️ Download Filtered Orders CSV",
    data=display_orders.to_csv(index=False).encode("utf-8"),
    file_name="Zippto_Filtered_Orders.csv",
    mime="text/csv"
)

st.divider()


# ---------------- EXPERIMENT ----------------
st.header("🧪 Free Delivery Experiment")

fig = px.bar(
    experiment,
    x="Group",
    y="Orders per User",
    color="Group",
    text_auto=".4f",
    title="Night Orders per Assigned User",
    hover_data=["Orders per User"]
)

st.plotly_chart(fig, use_container_width=True)

st.success(
    "Free delivery group recorded 14.85% higher "
    "night orders per assigned user than control."
)

with st.expander("See Experiment Details"):
    st.dataframe(
        experiment,
        hide_index=True,
        use_container_width=True
    )

st.divider()


# ---------------- DYNAMIC BUSINESS INSIGHTS ----------------

st.header("💡 Smart Business Insights")

with st.expander("📊 View Dynamic Key Findings", expanded=True):

    if not filtered_orders.empty:

        st.markdown(
            f"**Total filtered orders:** {len(filtered_orders):,}"
        )

        st.markdown(
            f"**Average order GMV:** ₹{filtered_orders['gmv'].mean():.2f}"
        )

        st.markdown(
            f"**Night orders:** {len(night_orders):,}"
        )

        if not filtered_city_data.empty:

            best_city = filtered_city_data.loc[
                filtered_city_data["Margin per Night Order"].idxmax()
            ]

            worst_city = filtered_city_data.loc[
                filtered_city_data["Margin per Night Order"].idxmin()
            ]

            st.success(
                f"Best performing city: {best_city['City']} "
                f"(₹{best_city['Margin per Night Order']:.2f} per order)"
            )

            st.error(
                f"Most loss-making city: {worst_city['City']} "
                f"(₹{worst_city['Margin per Night Order']:.2f} per order)"
            )

        else:
            st.info("No city profitability data available.")

    else:
        st.info("No orders available for the selected filters.")

with st.expander("🎯 Business Recommendations"):

    st.markdown("""
    1. Optimize late-night rider costs.
    2. Review operations in loss-making cities.
    3. Improve night order profitability.
    4. Monitor hourly order demand.
    5. Focus on customer retention.
    """)

st.divider()

# ---------------- DOWNLOAD ----------------
st.header("📥 Download Reports")

col1, col2 = st.columns(2)

with col1:
    st.download_button(
        "⬇️ Download Full Results CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="Zippto_Night_Owl_Results.csv",
        mime="text/csv",
        use_container_width=True
    )

with col2:
    st.download_button(
        "⬇️ Download Selected City Data",
        data=filtered_city_data.to_csv(index=False).encode("utf-8"),
        file_name="Zippto_Selected_Cities.csv",
        mime="text/csv",
        use_container_width=True
    )

st.caption("Zippto Night Owl | Interactive Business Analytics Dashboard")
