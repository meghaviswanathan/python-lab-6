import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Hospital Management Dashboard", layout="wide")

st.title("🏥 Hospital Management Dashboard")

df = pd.read_csv("hospital_data.csv")

st.header("Hospital Records")
st.dataframe(df)

st.header("Dataset Summary")

col1, col2, col3 = st.columns(3)

col1.metric("Total Patients", len(df))
col2.metric("Average Age", round(df["Age"].mean(),1))
col3.metric("Total Revenue", f"₹{df['Bill_Amount'].sum():,.0f}")

st.header("Data Analysis")

st.subheader("Patients by Department")
dept_count = df["Department"].value_counts()
st.write(dept_count)

st.subheader("Average Bill by Department")
avg_bill = df.groupby("Department")["Bill_Amount"].mean()
st.write(avg_bill)

st.subheader("Average Stay Duration")
stay = df.groupby("Department")["Days_Admitted"].mean()
st.write(stay)


st.header("Visualizations")

fig1, ax1 = plt.subplots()
dept_count.plot(kind="bar", ax=ax1)
ax1.set_title("Patients in Each Department")
ax1.set_xlabel("Department")
ax1.set_ylabel("Patients")
st.pyplot(fig1)

fig2, ax2 = plt.subplots()
df["Gender"].value_counts().plot(kind="pie", autopct="%1.1f%%", ax=ax2)
ax2.set_ylabel("")
ax2.set_title("Gender Distribution")
st.pyplot(fig2)

fig3, ax3 = plt.subplots()
ax3.hist(df["Age"], bins=10)
ax3.set_title("Age Distribution")
ax3.set_xlabel("Age")
ax3.set_ylabel("Frequency")
st.pyplot(fig3)
fig4, ax4 = plt.subplots()
avg_bill.plot(kind="bar", color="orange", ax=ax4)
ax4.set_title("Average Bill by Department")
ax4.set_ylabel("Average Bill (₹)")
st.pyplot(fig4)