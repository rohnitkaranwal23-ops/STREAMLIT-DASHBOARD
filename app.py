import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px


st.title("DRDO HR Interactive Dashboard")

df = pd.read_csv('drdo_hr_dataset_50.csv')
st.sidebar.header("Filter the Data")

# Multi-select for Department
selected_dept = st.sidebar.multiselect(
    "Select Department:",
    options=df["Department"].unique(),
    default=df["Department"].unique()
)

# Multi-select for Gender
selected_gender = st.sidebar.multiselect(
    "Select Gender:",
    options=df["Gender"].unique(),
    default=df["Gender"].unique()
)

mask = df["Department"].isin(selected_dept) & df["Gender"].isin(selected_gender)
df_filtered = df[mask]

# Create column
m1, m2, m3 = st.columns(3)

with m1:
    st.metric("Total Employees", len(df_filtered))
with m2:
    st.metric("Average Experience", f"{round(df_filtered['Years_of_Experience'].mean(), 1)} Yrs")
with m3:
    st.metric("Designations", df_filtered['Designation'].nunique())

st.markdown("---")

st.write("---")
st.subheader("Gender Count (Bar Chart)")
gender_counts = df_filtered['Gender'].value_counts()
st.bar_chart(gender_counts)


st.write("---")
st.subheader("Average Experience per Group (Line Chart)")
group_avg = df_filtered.groupby("Group")["Years_of_Experience"].mean()
st.line_chart(group_avg)


#department vs group 
st.subheader("Department vs Group Distribution")

pivot = pd.crosstab(df["Department"], df["Group"])

fig = px.imshow(
    pivot.values,
    x=pivot.columns,
    y=pivot.index,
    text_auto=True,
    color_continuous_scale="Blues"
)

st.plotly_chart(fig)

#department str
st.write("---")
st.subheader("Department Strength")

dept_count = df_filtered["Department"].value_counts().reset_index()
dept_count.columns = ["Department", "Count"]

fig = px.bar(dept_count, x="Department", y="Count", color="Department")
st.plotly_chart(fig)

#5chart 
st.write("---")
st.subheader("Top Experienced Employees")

top_df = df_filtered.nlargest(5, "Years_of_Experience")

fig = px.bar(
    top_df,
    x="Full_Name",
    y="Years_of_Experience",
    color="Department"
)

st.plotly_chart(fig)
#fig6 
st.write("---")
st.subheader("Department Contribution")

dept_count = df_filtered["Department"].value_counts().reset_index()
dept_count.columns = ["Department", "Count"]

fig = px.pie(
    dept_count,
    values="Count",
    names="Department",
    hole=0.5
)

st.plotly_chart(fig)