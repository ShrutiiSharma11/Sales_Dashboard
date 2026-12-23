from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Sales Dashboard", page_icon="📊", layout="wide")
DATA = Path(__file__).parent / "data"
BLUE, ORANGE = "#1F6F8B", "#F2A541"

@st.cache_data
def load(name):
    return pd.read_csv(DATA / f"{name}.csv.gz", low_memory=False)

def money(v):
    sign = "-" if v < 0 else ""
    v = abs(v)
    return f"{sign}₹{v/1e6:,.2f}M" if v >= 1e6 else f"{sign}₹{v:,.0f}"

def pick(df, column, label):
    chosen = st.sidebar.multiselect(label, sorted(df[column].dropna().astype(str).unique()))
    return df[df[column].astype(str).isin(chosen)] if chosen else df

def cards(items):
    for col, (label, value) in zip(st.columns(len(items)), items):
        col.metric(label, value, border=True)

def show(where, fig, title):
    fig.update_layout(title=title, height=340, margin=dict(l=10, r=10, t=45, b=10),
                      xaxis_title=None, yaxis_title=None)
    with where.container(border=True):
        st.plotly_chart(fig, width="stretch")

def bar(where, df, by, value, title, top=10, sideways=True):
    s = df.groupby(by)[value].sum().sort_values(ascending=False).head(top).reset_index()
    if sideways:
        fig = px.bar(s, x=value, y=by, orientation="h", color_discrete_sequence=[BLUE])
        fig.update_yaxes(autorange="reversed", type="category")
    else:
        fig = px.bar(s, x=by, y=value, color_discrete_sequence=[BLUE])
        fig.update_xaxes(type="category")
    show(where, fig, title)

def india():
    st.title("Amazon India Sales")
    df = load("Amazon")
    df = pick(df, "Month", "Month")
    df = pick(df, "Category", "Category")
    df = pick(df, "Fulfilment", "Fulfilment")
    if df.empty:
        st.info("No data for these filters.")
        return
    live = df[~df.StatusGroup.isin(["Cancelled", "Returned / Lost"])]
    sales, orders = live.Amount.sum(), live.OrderID.nunique()
    cards([("Net Sales", money(sales)), ("Orders", f"{orders:,}"), ("Units Sold", f"{live.Qty.sum():,.0f}"),
           ("Avg Order Value", money(sales / orders if orders else 0)),
           ("Cancel Rate", f"{(df.StatusGroup == 'Cancelled').mean():.1%}")])
    left, right = st.columns([2, 1])
    daily = live.groupby("Date").Amount.sum().reset_index()
    show(left, px.area(daily, x="Date", y="Amount", color_discrete_sequence=[BLUE]), "Daily net sales")
    bar(right, live, "Category", "Amount", "Net sales by category")
    a, b, c = st.columns(3)
    bar(a, live, "State", "Amount", "Top 10 states")
    bar(b, live, "Size", "Qty", "Units sold by size", top=15, sideways=False)
    status = df.StatusGroup.value_counts().reset_index()
    donut = px.pie(status, names="StatusGroup", values="count", hole=0.6)
    donut.update_traces(textposition="inside", textinfo="percent")
    donut.update_layout(legend=dict(orientation="h", y=-0.05), uniformtext_minsize=10, uniformtext_mode="hide")
    show(c, donut, "Order lines by status")

def international():
    st.title("International Sales")
    df = load("International")
    df = pick(df, "Month", "Month")
    df = pick(df, "Customer", "Customer")
    if df.empty:
        st.info("No data for these filters.")
        return
    total, pieces = df.Amount.sum(), df.Pieces.sum()
    cards([("Gross Sales", money(total)), ("Pieces Sold", f"{pieces:,.0f}"),
           ("Customers", f"{df.Customer.nunique():,}"), ("Avg Price / Piece", money(total / pieces if pieces else 0))])
    left, right = st.columns([2, 1])
    monthly = df.groupby(["MonthKey", "Month"]).Amount.sum().reset_index()
    show(left, px.bar(monthly, x="Month", y="Amount", color_discrete_sequence=[BLUE]), "Monthly gross sales")
    bar(right, df, "Size", "Pieces", "Pieces by size", top=12, sideways=False)
    a, b = st.columns(2)
    bar(a, df, "Customer", "Amount", "Top 10 customers")
    bar(b, df, "Style", "Amount", "Top 10 styles")
    st.subheader("Customer summary")
    summary = df.groupby("Customer")[["Pieces", "Amount"]].sum().sort_values("Amount", ascending=False)
    st.dataframe(summary, width="stretch")

def operations():
    st.title("Inventory, Pricing and Costs")
    stock = pick(load("Inventory"), "Category", "Stock category")
    price = pick(load("Pricing"), "Category", "Price category")
    expense = load("Expense")
    received = expense[expense.Type == "Received"].Amount.sum()
    spent = expense[expense.Type == "Expense"].Amount.sum()
    cards([("Stock Units", f"{stock.Stock.sum():,.0f}"), ("SKUs In Stock", f"{stock[stock.Stock > 0].SKU.nunique():,}"),
           ("Amount Received", money(received)), ("Total Expense", money(spent)), ("Balance", money(received - spent))])
    a, b, c = st.columns(3)
    bar(a, stock, "Category", "Stock", "Stock by category")
    bar(b, stock, "Size", "Stock", "Stock by size", top=15, sideways=False)
    bar(c, stock, "Color", "Stock", "Top 10 colors")
    mrp = price.groupby(["Platform", "Period"]).MRP.mean().reset_index()
    show(st, px.bar(mrp, x="Platform", y="MRP", color="Period", barmode="group",
                    color_discrete_sequence=[BLUE, ORANGE]), "Average MRP by platform")
    left, right = st.columns(2)
    left.subheader("Expense items")
    left.dataframe(expense[expense.Type == "Expense"][["Item", "Amount"]].sort_values("Amount", ascending=False),
                   hide_index=True, width="stretch")
    right.subheader("Warehouse rate comparison")
    right.dataframe(load("Warehouse"), hide_index=True, width="stretch")

st.navigation([
    st.Page(india, title="India Sales", default=True),
    st.Page(international, title="International Sales"),
    st.Page(operations, title="Stock, Pricing & Costs"),
], position="sidebar").run()
