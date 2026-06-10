from langchain_groq import ChatGroq
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from src.infrastructure.config import settings
from src.infrastructure.tools import support_tools
from src.infrastructure.rag import search_knowledge_base
from src.infrastructure.memory import get_customer_memory, add_customer_memory

# Initializing the ChatGroq LLM
llm = ChatGroq(
    api_key=settings.GROQ_API_KEY, 
    model_name="llama3-8b-8192"
)

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert AI customer support copilot. 
    Your goal is to draft a helpful, accurate, and polite response to a customer ticket.
    Use your tools to look up the customer's CRM info and billing status.
    Use the provided Knowledge Base Context to answer policy questions.
    Use the provided Customer Memory to personalize the response based on past interactions."""),
    ("human", """
    Ticket Message: {ticket_message}
    Customer ID: {customer_id}
    
    Knowledge Base Context:
    {kb_context}
    
    Customer Memory:
    {memory}
    
    Draft a response to the customer:""")
])

agent = create_tool_calling_agent(llm, support_tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=support_tools, verbose=True)

def generate_draft_response(ticket_id: str, customer_id: str, message: str) -> str:
    """The main orchestrator function triggered by the FastAPI backend."""
    
    # 1. Search the RAG Knowledge base for answers
    kb_results = search_knowledge_base(message)
    kb_context = "\n".join(kb_results)
    
    # 2. Retrieve persistent memory for the specific customer
    try:
        memory = get_customer_memory(customer_id)
    except Exception:
        memory = "No memory available."
    
    # 3. Run the AI Agent
    result = agent_executor.invoke({
        "ticket_message": message,
        "customer_id": customer_id,
        "kb_context": kb_context,
        "memory": memory
    })
    
    final_draft = result['output']
    
    # 4. Save the new interaction to Mem0 so the AI remembers it next time
    try:
        add_customer_memory(customer_id, f"Customer asked: {message}. Agent replied: {final_draft}")
    except Exception:
        pass
        
    return final_draft

# Quick test script
if __name__ == "__main__":
    print("Testing the Copilot Orchestrator...")
    try:
        test_draft = generate_draft_response(
            ticket_id="TKT-100", 
            customer_id="CUST-001", 
            message="Hi, I am Alice. How long do I have to ask for a refund? Also, can you check my billing tier?"
        )
        print(f"\n=== GENERATED DRAFT ===\n{test_draft}\n=======================")
    except Exception as e:
        print(f"Test failed. Make sure you have a valid GROQ_API_KEY in your .env file! Error: {e}")