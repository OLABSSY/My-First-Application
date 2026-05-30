import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_excel("employee_messy_dataset.xlsx")

st.text("all data sets")
st.dataframe(df)

st.write("THE FIRST FIVE")
st.dataframe(df.head())

st.write("THE LAST FIVE")
st.dataframe(df.tail())

if st.button("show all"):
   st.dataframe(df)

st.text("SALARY PERFORMANCE")
st.line_chart(df["Salary"])

st.text("PERFORMANCE OF DEPARTMENT BY SALARY")
st.bar_chart(df[["DeptID","Salary"]]) 
