from pydantic import BaseModel
from typing import List, Optional

# Blueprint for Customer Data
class Customer(BaseModel):
    customer_id: str
    name: str
    email: str
    subscription_tier: str

# Blueprint for Incoming Support Tickets
class SupportTicket(BaseModel):
    ticket_id: str
    customer_id: str
    issue_category: str
    message: str
    status: str = "open"

# Blueprint for the final AI-Generated Draft Response
class ResponseDraft(BaseModel):
    ticket_id: str
    generated_reply: str
    sources_used: List[str]