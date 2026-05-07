import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from src.mailer import send_bulk_emails

# Load environment variables securely
load_dotenv()

# Page Configuration
st.set_page_config(page_title="Email Automation Pro", layout="wide", page_icon="📧")

st.title("📧 Automated Email & Reminder Dashboard")
st.markdown("Easily upload contacts, customize templates, and dispatch campaigns.")

# Sidebar - Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    st.info("Set your `.env` file with EMAIL_ADDRESS and EMAIL_APP_PASSWORD.")
    st.markdown("### Expected CSV Columns:\n- `Name`\n- `Email`")

# Main UI Columns
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("1. Upload Contacts")
    uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])
    
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.dataframe(df, use_container_width=True)
        st.success(f"Loaded {len(df)} contacts successfully.")

with col2:
    st.subheader("2. Campaign Details")
    subject = st.text_input("Email Subject", "Your Upcoming Reminder")
    template = st.text_area(
        "Email Body Template", 
        "Hi {Name},\n\nThis is a friendly reminder regarding our upcoming meeting.\n\nBest,\nAutomated System",
        height=200
    )
    st.caption("Use `{Name}` to dynamically insert the recipient's name.")

st.divider()

# Action Area
st.subheader("3. Execution Controller")
col_dry, col_live = st.columns(2)

if uploaded_file is not None:
    with col_dry:
        if st.button("🔍 Run Dry Run (Simulation)", use_container_width=True):
            with st.spinner("Simulating campaign..."):
                results = send_bulk_emails(df, template, subject, dry_run=True)
                st.success("Dry Run Complete!")
                st.metric("Simulated Success", results.get("success_count", 0))
                st.dataframe(results.get("logs", []), use_container_width=True)

    with col_live:
        if st.button("🚀 Send Live Campaign", type="primary", use_container_width=True):
            # Check if credentials exist before trying to connect
            if not os.getenv("EMAIL_ADDRESS") or not os.getenv("EMAIL_APP_PASSWORD"):
                st.error("Credentials missing. Please check your .env file.")
            else:
                with st.spinner("Connecting to mail server..."):
                    results = send_bulk_emails(df, template, subject, dry_run=False)
                    
                    # Catch backend SMTP connection errors and display them safely
                    if "error" in results:
                        st.error(f"🚨 Connection Error: {results['error']}")
                    else:
                        st.success("Campaign Sent!")
                        col_s, col_f = st.columns(2)
                        col_s.metric("Successfully Sent", results.get("success_count", 0))
                        col_f.metric("Failed Deliveries", results.get("fail_count", 0))
                        st.dataframe(results.get("logs", []), use_container_width=True)
else:
    st.warning("Please upload a CSV file to begin.")