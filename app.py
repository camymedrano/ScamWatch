import streamlit as st
import pandas as pd
from pathlib import Path
st.set_page_config(page_title="ScamWatch",page_icon="🛡️",layout="wide")
st.title("🛡️ ScamWatch")
st.caption("FTC Consumer Sentinel Network · 2024 · Educational dashboard")
st.info("These are consumer reports, not a representative survey or verified incidents. Age is available for only 45% of 2024 fraud reports.")
age=pd.read_csv(Path(__file__).parent/"ftc_age_2024_transcribed.csv")
tab1,tab2,tab3=st.tabs(["Age comparisons","Fraud trends","Scam categories"])
with tab1:
 st.subheader("Who reports a financial loss?")
 st.bar_chart(age.set_index("age_group")["percent_reporting_loss"],y_label="Percent of filers reporting loss")
 st.subheader("How much do they lose?")
 st.bar_chart(age.set_index("age_group")["median_loss_usd"],y_label="Median reported loss (USD)")
 st.write("Among people filing fraud reports, younger filers more often report losing money; older filers report larger median losses.")
 st.dataframe(age,use_container_width=True,hide_index=True)
with tab2:
 st.subheader("Historical trend data")
 st.write("Upload a verified FTC trend CSV with `year` and `fraud_reports` columns.")
 upload=st.file_uploader("Trend CSV",type="csv",key="trends")
 if upload:
  df=pd.read_csv(upload)
  if {"year","fraud_reports"}.issubset(df.columns):st.line_chart(df.set_index("year")["fraud_reports"])
  else:st.error("Required columns: year, fraud_reports")
with tab3:
 st.subheader("Scam categories")
 st.write("Upload a verified FTC category CSV with `category`, `reports`, and `total_loss_usd` columns.")
 upload=st.file_uploader("Category CSV",type="csv",key="categories")
 if upload:
  df=pd.read_csv(upload)
  if {"category","reports","total_loss_usd"}.issubset(df.columns):
   metric=st.selectbox("Compare",["reports","total_loss_usd"])
   st.bar_chart(df.set_index("category")[metric])
  else:st.error("Required columns: category, reports, total_loss_usd")
st.markdown("Source: [FTC Consumer Sentinel Data Book 2024](https://www.ftc.gov/reports/consumer-sentinel-network-data-book-2024). Age values transcribed from page 13.")
