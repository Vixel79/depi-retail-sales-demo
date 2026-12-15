import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Sales Performance", page_icon="📈", layout="wide")
st.title("📈 Sales Performance Dashboard")
st.caption("A sample retail dataset exploring revenue, profit, product mix, and regional performance.")

@st.cache_data
def load_data():
    data_path = Path(__file__).resolve().parent / "data.csv"
    return pd.read_csv(data_path, parse_dates=["date"])

df = load_data()
with st.sidebar:
    st.header("Filters")
    regions = st.multiselect("Region", sorted(df.region.unique()), default=sorted(df.region.unique()))
    categories = st.multiselect("Category", sorted(df.category.unique()), default=sorted(df.category.unique()))
    dates = st.date_input("Date range", (df.date.min().date(), df.date.max().date()))
    start, end = dates if isinstance(dates, tuple) and len(dates) == 2 else (df.date.min().date(), df.date.max().date())
    d = df[df.region.isin(regions) & df.category.isin(categories) & df.date.between(pd.Timestamp(start), pd.Timestamp(end))]

c1,c2,c3,c4=st.columns(4)
c1.metric("Revenue", f"${d.revenue.sum():,.0f}")
c2.metric("Profit", f"${d.profit.sum():,.0f}")
c3.metric("Orders", f"{d.orders.sum():,}")
c4.metric("Profit margin", f"{d.profit.sum()/d.revenue.sum():.1%}" if d.revenue.sum() else "—")
monthly=d.assign(month=d.date.dt.to_period("M").dt.to_timestamp()).groupby("month",as_index=False)[["revenue","profit"]].sum()
left,right=st.columns(2)
left.plotly_chart(px.line(monthly,x="month",y=["revenue","profit"],markers=True,title="Monthly revenue and profit",labels={"value":"USD","month":"Month","variable":"Metric"}),use_container_width=True)
right.plotly_chart(px.bar(d.groupby("region",as_index=False).revenue.sum(),x="region",y="revenue",color="region",title="Revenue by region"),use_container_width=True)
left,right=st.columns(2)
left.plotly_chart(px.pie(d.groupby("category",as_index=False).revenue.sum(),names="category",values="revenue",hole=.45,title="Revenue mix by category"),use_container_width=True)
right.plotly_chart(px.scatter(d,x="revenue",y="profit",size="orders",color="category",hover_name="product",title="Product revenue vs. profit"),use_container_width=True)
st.subheader("Product detail")
st.dataframe(d.groupby(["product","category"],as_index=False)[["revenue","profit","orders"]].sum().sort_values("revenue",ascending=False),use_container_width=True,hide_index=True)
