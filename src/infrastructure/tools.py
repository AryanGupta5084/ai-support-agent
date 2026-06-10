import sqlite3
from langchain_core.tools import tool
from src.infrastructure.config import settings

def get_db_connection():
    """Helper function to connect to the SQLite database."""
    conn = sqlite3.connect(settings.SQLITE_DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@tool
def get_customer_info(customer_id: str) -> str:
    """Fetch customer details from the CRM using their customer ID. Use this to find out who you are talking to."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM customers WHERE customer_id = ?", (customer_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return f"Customer Found -> Name: {row['name']}, Email: {row['email']}, Tier: {row['subscription_tier']}"
    return "Customer not found in the CRM."

@tool
def get_billing_status(customer_id: str) -> str:
    """Check the billing and subscription tier status for a customer."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT subscription_tier FROM customers WHERE customer_id = ?", (customer_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        tier = row['subscription_tier']
        return f"Billing Status for {customer_id}: Active on the '{tier}' plan. No outstanding payments."
    return "Billing record not found."

support_tools = [get_customer_info, get_billing_status]

# Quick test script to verify the tools can talk to the database
if __name__ == "__main__":
    print("Testing CRM Tool:")
    print(get_customer_info.invoke("CUST-001"))
    
    print("\nTesting Billing Tool:")
    print(get_billing_status.invoke("CUST-002"))