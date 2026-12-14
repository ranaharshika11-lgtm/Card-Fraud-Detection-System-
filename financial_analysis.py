import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Card Portfolio Analytics Dashboard",
    page_icon="💳",
    layout="wide",
)

df = pd.read_csv("cards_data.csv")  # rename your file or change this path

# Accept alternate column names used in some versions of the dataset
df = df.rename(columns={
    "acct_open_date": "acct_open_dt",
    "card_on_dark_web": "cards_on_dark_web",
})

df["credit_limit_num"] = (
    df["credit_limit"].astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

def parse_month_year(series):
    """Parse 'MMYYYY' or 'MM/YYYY' strings into datetimes."""
    cleaned = series.astype(str).str.replace("/", "", regex=False).str.zfill(6)
    return pd.to_datetime(cleaned, format="%m%Y")


df["acct_open_dt"] = parse_month_year(df["acct_open_dt"])
df["open_year"] = df["acct_open_dt"].dt.year
df["expiry_year"] = parse_month_year(df["expires"]).dt.year

# Normalise text flags so comparisons are reliable
df["has_chip"] = df["has_chip"].astype(str).str.upper()
df["cards_on_dark_web"] = df["cards_on_dark_web"].astype(str).str.upper()

st.sidebar.header("Filter Portfolio")

selected_brands = st.sidebar.multiselect(
    "Card Brand",
    options=sorted(df["card_brand"].unique()),
    default=sorted(df["card_brand"].unique()),
)
selected_types = st.sidebar.multiselect(
    "Card Type",
    options=sorted(df["card_type"].unique()),
    default=sorted(df["card_type"].unique()),
)
selected_chip = st.sidebar.multiselect(
    "EMV Chip Enabled",
    options=sorted(df["has_chip"].unique()),
    default=sorted(df["has_chip"].unique()),
)
year_range = st.sidebar.slider(
    "Account Open Year",
    min_value=int(df["open_year"].min()),
    max_value=int(df["open_year"].max()),
    value=(int(df["open_year"].min()), int(df["open_year"].max())),
)

filtered_df = df[
    (df["card_brand"].isin(selected_brands))
    & (df["card_type"].isin(selected_types))
    & (df["has_chip"].isin(selected_chip))
    & (df["open_year"].between(year_range[0], year_range[1]))
]

st.title("💳 Card Portfolio & Risk Analytics Dashboard")
st.caption(
    "Interactive overview of card distribution, credit limits, "
    "security adoption, and account trends"
)

if filtered_df.empty:
    st.warning("No records match the selected filters. Adjust the sidebar filters.")
    st.stop()

total_cards = len(filtered_df)
unique_clients = filtered_df["client_id"].nunique()
avg_limit = filtered_df["credit_limit_num"].mean()
total_limit = filtered_df["credit_limit_num"].sum()
chip_rate = (filtered_df["has_chip"] == "YES").mean() * 100
dark_web_hits = (filtered_df["cards_on_dark_web"] != "NO").sum()

k1, k2, k3, k4, k5, k6 = st.columns(6)
k1.metric("Total Cards", f"{total_cards:,}")
k2.metric("Unique Clients", f"{unique_clients:,}")
k3.metric("Cards/Client", f"{total_cards / unique_clients:.2f}")
k4.metric("Avg Credit Limit", f"${avg_limit:,.0f}")
k5.metric("Total Exposure", f"${total_limit / 1e6:,.2f}M")
k6.metric("Chip Adoption", f"{chip_rate:.1f}%", f"{dark_web_hits} Dark Web Hits")

st.divider()

col1, col2 = st.columns(2)

with col1:
    brand_type_counts = (
        filtered_df.groupby(["card_brand", "card_type"])
        .size()
        .reset_index(name="count")
    )
    fig_brand = px.bar(
        brand_type_counts,
        x="card_brand",
        y="count",
        color="card_type",
        barmode="group",
        title="Card Volume by Brand & Type",
        labels={"card_brand": "Card Brand", "count": "Number of Cards", "card_type": "Card Type"},
        text_auto=True,
    )
    st.plotly_chart(fig_brand, use_container_width=True)

with col2:
    type_counts = filtered_df["card_type"].value_counts().reset_index()
    type_counts.columns = ["card_type", "count"]
    fig_pie = px.pie(
        type_counts,
        names="card_type",
        values="count",
        hole=0.45,
        title="Portfolio Share by Card Type",
    )
    st.plotly_chart(fig_pie, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    fig_box = px.box(
        filtered_df,
        x="card_brand",
        y="credit_limit_num",
        color="card_type",
        title="Credit Limit Distribution by Brand & Type",
        labels={"card_brand": "Card Brand", "credit_limit_num": "Credit Limit ($)", "card_type": "Card Type"},
    )
    st.plotly_chart(fig_box, use_container_width=True)

with col4:
    avg_limit_df = (
        filtered_df.groupby(["card_brand", "card_type"])["credit_limit_num"]
        .mean()
        .reset_index()
    )
    fig_avg = px.bar(
        avg_limit_df,
        x="card_brand",
        y="credit_limit_num",
        color="card_type",
        barmode="group",
        title="Average Credit Limit ($) by Brand & Type",
        labels={"card_brand": "Card Brand", "credit_limit_num": "Avg Limit ($)", "card_type": "Card Type"},
        text_auto=".0f",
    )
    st.plotly_chart(fig_avg, use_container_width=True)

col5, col6 = st.columns(2)

with col5:
    yearly_opens = (
        filtered_df.groupby(["open_year", "card_brand"])
        .size()
        .reset_index(name="cards_opened")
    )
    fig_trend = px.area(
        yearly_opens,
        x="open_year",
        y="cards_opened",
        color="card_brand",
        title="Account Openings Over Time by Brand",
        labels={"open_year": "Account Open Year", "cards_opened": "Cards Opened", "card_brand": "Brand"},
    )
    st.plotly_chart(fig_trend, use_container_width=True)

with col6:
    pin_chip = (
        filtered_df.groupby(["year_pin_last_changed", "has_chip"])
        .size()
        .reset_index(name="count")
    )
    fig_pin = px.bar(
        pin_chip,
        x="year_pin_last_changed",
        y="count",
        color="has_chip",
        title="Last PIN Change Year vs. EMV Chip Status",
        labels={
            "year_pin_last_changed": "Year PIN Last Changed",
            "count": "Number of Cards",
            "has_chip": "Has Chip",
        },
    )
    st.plotly_chart(fig_pin, use_container_width=True)

st.divider()


st.subheader("📌 Key Analytical Insights")

brand_counts = filtered_df["card_brand"].value_counts()
top_brand = brand_counts.idxmax()
top_brand_pct = brand_counts.max() / total_cards * 100
top_type = filtered_df["card_type"].value_counts().idxmax()
highest_limit_row = filtered_df.loc[filtered_df["credit_limit_num"].idxmax()]
no_chip_count = (filtered_df["has_chip"] == "NO").sum()
open_counts = filtered_df["open_year"].value_counts()
peak_open_year = open_counts.idxmax()
peak_open_count = open_counts.max()

i1, i2 = st.columns(2)
with i1:
    st.info(
        f"**Market Leader:** **{top_brand}** dominates the filtered selection with "
        f"**{top_brand_pct:.1f}%** share, while **{top_type}** is the most issued card category."
    )
    st.success(
        f"**Peak Credit Exposure:** Highest single card limit is "
        f"**${highest_limit_row['credit_limit_num']:,.0f}** "
        f"({highest_limit_row['card_brand']} {highest_limit_row['card_type']}, "
        f"Client ID `{highest_limit_row['client_id']}`)."
    )
with i2:
    st.warning(
        f"**Security Upgrade Opportunity:** **{no_chip_count:,} cards "
        f"({100 - chip_rate:.1f}%)** lack an EMV chip and should be prioritized "
        f"for physical card reissue."
    )
    st.info(
        f"**Growth Surge:** Account issuance peaked in **{peak_open_year}** with "
        f"**{peak_open_count:,} cards** opened, and **{dark_web_hits:,} cards** "
        f"are currently flagged on the dark web."
    )

with st.expander("🔍 View Filtered Card Records"):
    st.dataframe(
        filtered_df.drop(columns=["credit_limit_num", "acct_open_dt", "open_year", "expiry_year"]),
        use_container_width=True,
    )