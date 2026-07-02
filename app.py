import streamlit as st

st.set_page_config(page_title="Loan Approval Prediction", page_icon="🏦", layout="wide")

st.title("🏦 Loan Approval Prediction System")
st.write("Fill the applicant details below.")

name = st.text_input("Applicant Name")
age = st.number_input("Age", 18, 70, 25)

gender = st.selectbox("Gender", ["Male", "Female"])

employment = st.selectbox("Employment", ["Salaried", "Self Employed"])

income = st.number_input("Monthly Income (₹)", 0, 1000000, 30000)

loan = st.number_input("Loan Amount (₹)", 0, 5000000, 200000)

credit = st.selectbox("Credit History", ["Good", "Bad"])

if st.button("Predict Loan Approval"):

    if income >= 30000 and credit == "Good":
        st.success("✅ Loan Approved")
    else:
        st.error("❌ Loan Rejected")

    st.subheader("Applicant Details")
    st.write("Name :", name)
    st.write("Age :", age)
    st.write("Gender :", gender)
    st.write("Employment :", employment)
    st.write("Income :", income)
    st.write("Loan Amount :", loan)
    st.write("Credit History :", credit)