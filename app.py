import pandas as pd
import streamlit as st #these arent enough, you need the requirements.txt file

st.title("churn baby churn!")

df=pd.read_csv("Telco_customer_churn.csv") #/content doesnt exist in github, and it doesnt run in jupiter, so remove the /content

#add in a filter
contract = st.selectbox("Pick a contract type", ["Month-to-month", "One year", "Two year"])

filtered = df[df["Contract"] == contract]

#write some metrics
st.write("Customers:", len(filtered))
st.write("Churn rate:", round(filtered["Churn Value"].mean(), 3))

st.dataframe(filtered) #shows dataset

#add a bar chart
churn_by_internet = filtered.groupby("Internet Service")["Churn Value"].mean()

st.bar_chart(churn_by_internet)

#add line chart
churn_by_tenure = filtered.groupby("Tenure Months")["Churn Value"].mean()
st.line_chart(churn_by_tenure)
