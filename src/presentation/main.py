from fastapi import FastAPI, HTTPException
from src.domain.models import SupportTicket, ResponseDraft
from src.infrastructure.database import get_connection
from src.application.copilot import generate_draft_response

app = FastAPI(title="AI Support Copilot API")

@app.post("/api/tickets/", response_model=ResponseDraft)
def submit_ticket(ticket: SupportTicket):
    """Endpoint to receive a new support ticket and generate an AI draft response."""
    
    # 1. Generates the draft using the copilot orchestrator
    draft_text = generate_draft_response(
        ticket_id=ticket.ticket_id,
        customer_id=ticket.customer_id,
        message=ticket.message
    )
    
    # 2. Saves the ticket and the AI draft to the SQLite database
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Inserting the incoming ticket
        cursor.execute('''
            INSERT OR IGNORE INTO tickets (ticket_id, customer_id, issue_category, message, status)
            VALUES (?, ?, ?, ?, ?)
        ''', (ticket.ticket_id, ticket.customer_id, ticket.issue_category, ticket.message, ticket.status))
        
        # Inserting the AI generated draft
        cursor.execute('''
            INSERT OR IGNORE INTO drafts (ticket_id, generated_reply, sources_used)
            VALUES (?, ?, ?)
        ''', (ticket.ticket_id, draft_text, "RAG, CRM, Mem0"))
        
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    finally:
        conn.close()
    
    # 3. Returns the generated draft using Pydantic schema
    return ResponseDraft(
        ticket_id=ticket.ticket_id,
        generated_reply=draft_text,
        sources_used=["RAG Knowledge Base", "Mock CRM", "Mem0"]
    )

@app.get("/api/tickets/")
def get_all_tickets():
    """Retrieve all open tickets to display on the Streamlit dashboard."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tickets")
    tickets = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return tickets