import sqlite3
import json
from src.infrastructure.config import settings

def get_connection():
    """Establish a connection to the SQLite database."""
    conn = sqlite3.connect(settings.SQLITE_DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Create the necessary tables if they don't already exist."""
    conn = get_connection()
    cursor = conn.cursor()
    
    # 1. Customers Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            customer_id TEXT PRIMARY KEY,
            name TEXT,
            email TEXT,
            subscription_tier TEXT
        )
    ''')
    
    # 2. Tickets Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tickets (
            ticket_id TEXT PRIMARY KEY,
            customer_id TEXT,
            issue_category TEXT,
            message TEXT,
            status TEXT
        )
    ''')
    
    # 3. Drafts Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS drafts (
            ticket_id TEXT PRIMARY KEY,
            generated_reply TEXT,
            sources_used TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

def seed_mock_crm():
    """Inject some dummy data so the AI has customers to look up."""
    conn = get_connection()
    cursor = conn.cursor()
    
    dummy_customers = [
        ('CUST-001', 'Alice Smith', 'alice@example.com', 'Premium'),
        ('CUST-002', 'Bob Jones', 'bob@example.com', 'Basic')
    ]
    
    cursor.executemany('''
        INSERT OR IGNORE INTO customers (customer_id, name, email, subscription_tier)
        VALUES (?, ?, ?, ?)
    ''', dummy_customers)
    
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    seed_mock_crm()
    print(f"Database initialized at {settings.SQLITE_DB_PATH} with mock CRM data!")