import pandas as pd
import streamlit as st

st.set_page_config(page_title="GPU Compute Vendor TCO Simulator", layout="wide")

st.title("⚡ GPU Compute Vendor TCO & Goodput Simulator")
st.markdown(
    "Compare **AWS (Hyperscaler)**, **CoreWeave (Neocloud)**, and **Regional Cloud** on "
    "**True Cost per Productive GPU-Hour**—accounting for cluster reliability (goodput), "
    "engineering setup overhead, and actual utilization."
)

# Sidebar Controls
st.sidebar.header("🎛 Cluster & Scenario Controls")
num_gpus = st.sidebar.slider("Cluster Size (Number of H100 GPUs)", min_value=16, max_value=512, value=100, step=16)
hours_per_month = st.sidebar.number_input("Hours per Month", min_value=100, max_value=744, value=720, step=24)
scenario = st.sidebar.radio("Utilization Scenario", ["Normal (75% Utilization)", "Worst-Case (40% Utilization)", "Custom"])

if scenario == "Normal (75% Utilization)":
    utilization = 0.75
elif scenario == "Worst-Case (40% Utilization)":
    utilization = 0.40
else:
    utilization = st.sidebar.slider("Custom Utilization (%)", min_value=10, max_value=100, value=65) / 100.0

st.sidebar.markdown("---")
st.sidebar.subheader("Vendor Assumptions")
aws_goodput = st.sidebar.slider("AWS Goodput (%)", 50, 100, 98) / 100.0
cw_goodput = st.sidebar.slider("CoreWeave Goodput (%)", 50, 100, 88) / 100.0
reg_goodput = st.sidebar.slider("Regional Cloud Goodput (%)", 50, 100, 72) / 100.0

vendors = [
    {"Vendor": "AWS (Hyperscaler)", "Sticker Price ($/hr)": 7.00, "Goodput": aws_goodput, "Setup Cost ($)": 0},
    {"Vendor": "CoreWeave (Neocloud)", "Sticker Price ($/hr)": 3.20, "Goodput": cw_goodput, "Setup Cost ($)": 5000},
    {"Vendor": "Regional Cloud", "Sticker Price ($/hr)": 2.40, "Goodput": reg_goodput, "Setup Cost ($)": 25000},
]

df = pd.DataFrame(vendors)
df["Monthly Sticker Bill ($)"] = df["Sticker Price ($/hr)"] * num_gpus * hours_per_month
df["Effective $/GPU-hr"] = df["Sticker Price ($/hr)"] / df["Goodput"]
df["True Monthly TCO ($)"] = df["Monthly Sticker Bill ($)"] + df["Setup Cost ($)"]
df["Productive GPU Hours"] = num_gpus * hours_per_month * df["Goodput"] * utilization
df["True Cost / Productive Hr ($)"] = df["True Monthly TCO ($)"] / df["Productive GPU Hours"]
df["Wasted Spend ($)"] = df["True Monthly TCO ($)"] - (df["Productive GPU Hours"] * df["Sticker Price ($/hr)"])

min_cost = df["True Cost / Productive Hr ($)"].min()
df["Verdict"] = df["True Cost / Productive Hr ($)"].apply(
    lambda x: "🏆 WINNER - BEST VALUE" if x == min_cost else "EXPENSIVE"
)

winner_row = df.loc[df["True Cost / Productive Hr ($)"].idxmin()]
aws_tco = df.loc[df["Vendor"] == "AWS (Hyperscaler)", "True Monthly TCO ($)"].values[0]
savings_vs_aws = aws_tco - winner_row["True Monthly TCO ($)"]

# Top KPI Cards
col1, col2, col3 = st.columns(3)
col1.metric("Recommended Vendor", winner_row["Vendor"])
col2.metric("Winning True Cost / Productive Hr", f"${winner_row['True Cost / Productive Hr ($)']:.2f}")
col3.metric("Monthly Savings vs. AWS", f"${savings_vs_aws:,.0f}")

st.markdown("### 📊 Full Vendor Unit-Economics Comparison")
display_df = df.copy()
display_df["Goodput"] = (display_df["Goodput"] * 100).map("{:.1f}%".format)
for col in ["Sticker Price ($/hr)", "Effective $/GPU-hr", "True Cost / Productive Hr ($)"]:
    display_df[col] = display_df[col].map("${:.2f}".format)
for col in ["Setup Cost ($)", "Monthly Sticker Bill ($)", "True Monthly TCO ($)", "Wasted Spend ($)"]:
    display_df[col] = display_df[col].map("${:,.0f}".format)
display_df["Productive GPU Hours"] = display_df["Productive GPU Hours"].map("{:,.0f}".format)

st.dataframe(display_df, use_container_width=True, hide_index=True)

st.markdown("### 📈 True Cost per Productive Hour ($/hr) by Vendor")
chart_data = df.set_index("Vendor")["True Cost / Productive Hr ($)"]
st.bar_chart(chart_data)
