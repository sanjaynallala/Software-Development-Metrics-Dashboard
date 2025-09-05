import streamlit as st
import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("software_metrics.csv")

st.set_page_config(page_title="Software Development Metrics Dashboard", layout="wide")
st.title("📊 Software Development Metrics Dashboard")
st.write("Track project health across 100 sprints: commits, bugs, tasks, and deployments")

# -------------------- Key Metrics --------------------
st.subheader("🔹 Key Metrics")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Commits", df["Commits"].sum())
col2.metric("Total Bugs", df["BugsReported"].sum())
col3.metric("Bugs Resolved", df["BugsResolved"].sum())
col4.metric("Total Deployments", df["Deployments"].sum())

# -------------------- Commits Trend --------------------
st.subheader("📈 Commits per Sprint")
fig_commits = px.line(df, x="Sprint", y="Commits", markers=True, title="Commits Trend")
st.plotly_chart(fig_commits, use_container_width=True)

# -------------------- Bugs Reported vs Resolved --------------------
st.subheader("🐞 Bugs Reported vs Resolved")
fig_bugs = px.bar(df, x="Sprint", y=["BugsReported", "BugsResolved"],
                  barmode="group", title="Bug Tracking")
st.plotly_chart(fig_bugs, use_container_width=True)

# -------------------- Task Completion % --------------------
df["TaskCompletion%"] = (df["TasksCompleted"] / df["TasksTotal"]) * 100
st.subheader("✅ Task Completion %")
fig_tasks = px.bar(df, x="Sprint", y="TaskCompletion%", text_auto=True, title="Task Completion Rate")
st.plotly_chart(fig_tasks, use_container_width=True)

# -------------------- Deployment Trend --------------------
st.subheader("🚀 Deployments per Sprint")
fig_deploy = px.line(df, x="Sprint", y="Deployments", markers=True, title="Deployment Frequency")
st.plotly_chart(fig_deploy, use_container_width=True)

# -------------------- Pie Chart --------------------
st.subheader("🥧 Bugs Resolved vs Unresolved")
total_resolved = df["BugsResolved"].sum()
total_reported = df["BugsReported"].sum()
total_unresolved = total_reported - total_resolved

fig_pie = px.pie(
    names=["Resolved Bugs", "Unresolved Bugs"],
    values=[total_resolved, total_unresolved],
    title="Overall Bug Resolution Status"
)
st.plotly_chart(fig_pie, use_container_width=True)

# -------------------- Filter by Sprint --------------------
st.subheader("🔎 Filter by Sprint Range")
min_sprint, max_sprint = st.slider(
    "Select sprint range", 1, int(df["Sprint"].max()), (1, int(df["Sprint"].max()))
)
filtered_df = df[(df["Sprint"] >= min_sprint) & (df["Sprint"] <= max_sprint)]
st.write(filtered_df)

st.success("Dashboard ready! Use the filter to explore specific sprint ranges.")
