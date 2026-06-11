import streamlit as st
import requests

# The URL where our FastAPI server is running
API_URL = "http://backend:8000/api/tickets/"

# Configures the Streamlit page
st.set_page_config(page_title="AI Support Copilot - CI/CD Live!", layout="wide")
st.title("🤖 AI-Powered Customer Support Copilot")
st.markdown("Automate context gathering and draft personalized responses using RAG, Mem0, and CRM Tool Calling.")

# Sidebar for submitting a new ticket
with st.sidebar:
    st.header("Submit a New Ticket")
    with st.form("ticket_form"):
        ticket_id = st.text_input("Ticket ID (e.g., TKT-101)")
        customer_id = st.text_input("Customer ID (e.g., CUST-001)")
        category = st.selectbox("Issue Category", ["Billing", "Technical Support", "General Inquiry"])
        message = st.text_area("Customer Message")
        submit_button = st.form_submit_button("Generate AI Draft")

        if submit_button:
            if ticket_id and customer_id and message:
                payload = {
                    "ticket_id": ticket_id,
                    "customer_id": customer_id,
                    "issue_category": category,
                    "message": message,
                    "status": "open"
                }
                # Show a loading spinner while the AI thinks
                with st.spinner("AI is thinking... searching Knowledge Base, checking CRM, and reviewing Memory..."):
                    try:
                        response = requests.post(API_URL, json=payload)
                        if response.status_code == 200:
                            st.success("Draft Generated Successfully!")
                            data = response.json()
                            st.write("**Generated AI Draft:**")
                            st.info(data.get("generated_reply"))
                            st.write("**Sources Used:**", ", ".join(data.get("sources_used", [])))
                        else:
                            st.error(f"Error: {response.text}")
                    except requests.exceptions.ConnectionError:
                        st.error("Could not connect to the FastAPI backend. Is your uvicorn server running?")
            else:
                st.warning("Please fill in all fields.")

# Main area to view all tickets stored in the SQLite database
st.header("Open Support Tickets")
if st.button("Refresh Tickets"):
    try:
        response = requests.get(API_URL)
        if response.status_code == 200:
            tickets = response.json()
            if tickets:
                for t in tickets:
                    with st.expander(f"Ticket: {t['ticket_id']} | Customer: {t['customer_id']} | Category: {t['issue_category']}"):
                        st.write(f"**Status:** {t['status']}")
                        st.write(f"**Message:** {t['message']}")
            else:
                st.info("No tickets found in the database.")
        else:
            st.error("Failed to load tickets.")
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the FastAPI backend. Is your uvicorn server running?")