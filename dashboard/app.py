import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from recommendation import recommend

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide", page_title="Factory Optimization")

st.title("🚀 Factory Optimization Dashboard")

# ---------------- SIDEBAR ----------------
st.sidebar.header("User Inputs")

units = st.sidebar.slider("Units",1,100,20)
sales = st.sidebar.slider("Sales",10,500,100)
region = st.sidebar.selectbox("Region",["West","East","Central"])
ship_mode = st.sidebar.selectbox("Ship Mode",["Standard","Express"])

region_map = {"West":0,"East":1,"Central":2}
ship_map = {"Standard":0,"Express":1}

region_val = region_map[region]
ship_val = ship_map[ship_mode]

# ---------------- MAIN ----------------
if st.sidebar.button("Run Optimization"):

    with st.spinner("🚀 Optimizing factory allocation..."):
        df = recommend(units,sales,region_val,ship_val)

    current_lead_time = 6

    best_factory = df.iloc[0]["Factory"]
    best_time = df.iloc[0]["Lead Time"]

    improvement = ((current_lead_time - best_time) / current_lead_time) * 100

    # -------- KPI SECTION --------
    st.markdown("## 📊 Performance Overview")

    col1,col2,col3 = st.columns(3)

    col1.metric("Current Lead Time", f"{current_lead_time} days")

    col2.metric(
        "Optimized Lead Time",
        f"{round(best_time,2)} days",
        delta=f"{round(improvement,1)}% improvement"
    )

    col3.metric(
        "Status",
        "🟢 Excellent" if improvement > 30 else "🟡 Moderate" if improvement > 10 else "🔴 Low"
    )

    st.divider()

    # -------- COMPARISON CHART --------
    st.markdown("## 📊 Before vs After Comparison")

    comp_df = pd.DataFrame({
        "Type": ["Current","Optimized"],
        "Lead Time": [current_lead_time, best_time]
    })

    fig_comp = px.bar(
        comp_df,
        x="Type",
        y="Lead Time",
        color="Type",
        text="Lead Time"
    )

    fig_comp.update_traces(textposition='outside')

    fig_comp.update_layout(template="plotly_white")

    st.plotly_chart(fig_comp, use_container_width=True)

    st.divider()

    # -------- TABLE + FACTORY CHART --------
    colA, colB = st.columns(2)

    with colA:
        st.markdown("## 📋 Recommendation Table")
        st.dataframe(df)

        st.download_button(
            label="📥 Download Results",
            data=df.to_csv(index=False),
            file_name="factory_results.csv",
            mime="text/csv"
        )

    with colB:
        st.markdown("## 📈 Factory Comparison")

        fig = px.bar(
            df,
            x="Factory",
            y="Lead Time",
            color="Factory",
            text="Lead Time"
        )

        fig.update_traces(textposition='outside')
        fig.update_layout(template="plotly_white")

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # -------- INSIGHT --------
    st.markdown("## 💡 Key Insight")

    if improvement > 30:
        st.success(f"{best_factory} drastically improves delivery time by {round(improvement,1)}% 🚀")
    elif improvement > 10:
        st.info(f"{best_factory} provides moderate improvement of {round(improvement,1)}%")
    else:
        st.warning(f"Only small improvement of {round(improvement,1)}% — consider other strategies")

    # -------- PROFIT --------
    cost = sales * 0.6
    profit = sales - cost

    st.markdown("## 💰 Profit Analysis")

    if profit > 150:
        st.success(f"High Profit Scenario: ₹{profit}")
    else:
        st.info(f"Estimated Profit: ₹{profit}")

# -------- MAP --------
st.divider()
st.markdown("## 🌍 Factory Locations")

map_data = pd.DataFrame({
    "Factory":["Lot's O Nuts","Wicked Choccy's","Sugar Shack"],
    "lat":[32.88,32.07,48.11],
    "lon":[-111.76,-81.08,-96.18]
})

st.map(map_data)