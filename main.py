import streamlit as st
from app.risk_assessment import calculate_risk_score
from app.portfolio_engine import get_portfolio_allocation
from app.backtest import simulate_backtest

st.title("📈 Robo-Advisor for Beginner Investors")

with st.form("risk_form"):
    st.subheader("🧠 Risk Assessment Questionnaire")
    q1 = st.slider("Do you prefer stable returns?", 1, 10)
    q2 = st.slider("How do you react to market volatility?", 1, 10)
    q3 = st.slider("What's your investment horizon?", 1, 10)
    submitted = st.form_submit_button("Submit")

    if submitted:
        risk_score = calculate_risk_score([q1, q2, q3])
        st.session_state.risk_score = risk_score
        st.success(f"Risk Score: {risk_score}")

if "risk_score" in st.session_state:
    st.subheader("📊 Recommended Portfolio Allocation")
    allocation = get_portfolio_allocation(st.session_state.risk_score)
    st.bar_chart(allocation)

    if st.button("Simulate Performance"):
        hist_data = simulate_backtest(["SPY", "BTC-USD"])
        st.line_chart(hist_data)