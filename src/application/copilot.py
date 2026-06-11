from langchain_groq import ChatGroq
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from src.infrastructure.config import settings
from src.infrastructure.tools import support_tools
from src.infrastructure.rag import search_knowledge_base
from src.infrastructure.memory import get_customer_memory, add_customer_memory

# Initialize the ChatGroq LLM
# We use the fast llama3 model provided by Groq
llm = ChatGroq(
    api_key=settings.GROQ_API_KEY, 
    model_name="llama-3.1-8b-instant"
)

# Create the master prompt for the AI Copilot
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
    
    Draft a response to the customer:"""),
    # This placeholder is required for the agent to store its tool-calling thoughts!
    MessagesPlaceholder(variable_name="agent_scratchpad")
])

# Construct the intelligent agent that has access to your CRM tools
agent = create_tool_calling_agent(llm, support_tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=support_tools, verbose=True)

def generate_draft_response(ticket_id: str, customer_id: str, message: str) -> str:
    """The main orchestrator function triggered by the FastAPI backend."""
    
    # 1. Search the RAG Knowledge base for answers
    kb_results = search_knowledge_base(message)
    kb_context = "\n".join(kb_results)
    
    # 2. Retrieve persistent memory for this specific customer
    try:
        memory = get_customer_memory(customer_id)
    except Exception:
        memory = "No memory available."
    
    # 3. Run the AI Agent (It will automatically use tools if needed!)
    result = agent_executor.invoke({
        "ticket_message": message,
        "customer_id": customer_id,
        "kb_context": kb_context,
        "memory": memory
    })
    
    final_draft = result['output']
    
    # 4. Save this new interaction to Mem0 so the AI remembers it next time
    try:
        add_customer_memory(customer_id, f"Customer asked: {message}. Agent replied: {final_draft}")
    except Exception:
        pass 
        
    return final_draft