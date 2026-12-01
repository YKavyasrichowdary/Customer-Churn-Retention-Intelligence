import streamlit as st
import pandas as pd
import plotly.express as px
st.set_page_config(page_title="Customer Churn & Retention Intelligence",page_icon="🎯",layout="wide")
st.markdown("""<style>.stApp{background:#0b1020;color:#e8edf7} [data-testid="stSidebar"]{background:#111a2e} div[data-testid="metric-container"]{background:#151f35;border:1px solid #263550;padding:14px;border-radius:13px} h1,h2,h3{color:#f3f6fc!important}</style>""",unsafe_allow_html=True)
df=pd.read_csv("data/customer_churn.csv",parse_dates=["Customer_ID"])
st.title("🎯 Customer Churn & Retention Intelligence")
st.caption("Customer lifecycle analytics | Synthetic portfolio dataset")

df["Churn_Flag"]=(df.Churn=="Yes").astype(int)
with st.sidebar:
 regions=st.multiselect("Region",sorted(df.Region.unique()),default=sorted(df.Region.unique()))
 contracts=st.multiselect("Contract",sorted(df.Contract_Type.unique()),default=sorted(df.Contract_Type.unique()))
 services=st.multiselect("Internet service",sorted(df.Internet_Service.unique()),default=sorted(df.Internet_Service.unique()))
 max_tenure=st.slider("Maximum tenure (months)",1,72,72)
d=df[df.Region.isin(regions)&df.Contract_Type.isin(contracts)&df.Internet_Service.isin(services)&(df.Tenure_Months<=max_tenure)]
if d.empty: st.warning("No data for these filters."); st.stop()
a,b,c,e=st.columns(4); a.metric("Customers",f"{len(d):,}"); b.metric("Churn rate",f"{d.Churn_Flag.mean():.1%}"); c.metric("Monthly revenue at risk",f"₹{d.loc[d.Churn_Flag==1,'Monthly_Charges'].sum():,.0f}"); e.metric("Average tenure",f"{d.Tenure_Months.mean():.1f} mo")
l,r=st.columns(2)
with l:
 x=d.groupby("Contract_Type",as_index=False).Churn_Flag.mean(); x["Churn rate %"]=x.Churn_Flag*100
 st.subheader("Churn by contract"); st.plotly_chart(px.bar(x,x="Contract_Type",y="Churn rate %",text_auto=".1f",template="plotly_dark",color="Churn rate %"),use_container_width=True)
with r: st.subheader("Tenure distribution"); st.plotly_chart(px.histogram(d,x="Tenure_Months",color="Churn",nbins=24,barmode="overlay",template="plotly_dark"),use_container_width=True)
l,r=st.columns(2)
with l: st.subheader("Charges vs tenure"); st.plotly_chart(px.scatter(d,x="Tenure_Months",y="Monthly_Charges",color="Churn",size="Total_Charges",hover_data=["Customer_ID"],template="plotly_dark"),use_container_width=True)
with r:
 x=d.groupby("Tech_Support",as_index=False).Churn_Flag.mean(); x["Churn rate %"]=x.Churn_Flag*100
 st.subheader("Churn by support"); st.plotly_chart(px.bar(x,x="Tech_Support",y="Churn rate %",text_auto=".1f",template="plotly_dark",color="Tech_Support"),use_container_width=True)
st.subheader("Segment detail"); st.dataframe(d.groupby(["Contract_Type","Internet_Service"],as_index=False).agg(Customers=("Customer_ID","count"),Churn_Rate=("Churn_Flag","mean"),Monthly_Charges=("Monthly_Charges","sum")),use_container_width=True)
st.download_button("Download filtered CSV",d.to_csv(index=False).encode(),"filtered_churn.csv")
