# Knowledge Retrieval (RAG) - Google ADK Example
# Minimal implementation with Google Search and Vertex AI RAG

from google import genai
from google.genai import types
from google.genai.tools import google_search
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Example 1: RAG with Google Search
print("Example 1: RAG with Google Search")

search_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    You are a research assistant that uses Google Search to find current information.
    
    When answering questions:
    1. Use Google Search to find relevant information
    2. Cite your sources
    3. Provide up-to-date information
    """,
    tools=[google_search]
)

response = search_agent.generate_content(
    "What are the latest developments in quantum computing?"
)
print(response.text)

# Example 2: RAG with Grounding (Simulated)
print("\n" + "="*50)
print("Example 2: Document-Grounded Responses")

# Simulated document context
company_docs = """
Company Refund Policy (Updated Jan 2024):
- Refunds available within 30 days of purchase
- Processing time: 7 business days
- Contact: support@company.com

Shipping Policy:
- Standard: 5-7 business days
- Express: 2-3 business days
- Free shipping on orders over $50
"""

grounded_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction=f"""
    You are a customer support agent with access to company policies.
    
    Company Documentation:
    {company_docs}
    
    When answering questions:
    1. Use ONLY the information from company documentation
    2. If information is not in the documentation, say "I don't have that information"
    3. Cite the specific policy section
    """
)

response = grounded_agent.generate_content("What is the refund policy?")
print(response.text)

# Example 3: Vertex AI RAG (Configuration Example)
print("\n" + "="*50)
print("Example 3: Vertex AI RAG Configuration")

# Note: This requires actual Vertex AI RAG Corpus setup
# Showing configuration pattern only

vertex_rag_config = {
    "rag_corpus": "projects/PROJECT_ID/locations/us-central1/ragCorpora/CORPUS_ID",
    "similarity_top_k": 5,
    "vector_distance_threshold": 0.7
}

print("Vertex AI RAG Configuration:")
print(f"- Corpus: {vertex_rag_config['rag_corpus']}")
print(f"- Top-K: {vertex_rag_config['similarity_top_k']}")
print(f"- Distance Threshold: {vertex_rag_config['vector_distance_threshold']}")

# Example usage (requires actual setup):
# from google.adk.memory import VertexAiRagMemoryService
# 
# memory = VertexAiRagMemoryService(
#     rag_corpus=vertex_rag_config['rag_corpus'],
#     similarity_top_k=vertex_rag_config['similarity_top_k'],
#     vector_distance_threshold=vertex_rag_config['vector_distance_threshold']
# )
# 
# rag_agent = client.agentic.agents.create(
#     model="gemini-2.0-flash-exp",
#     memory=memory
# )

# Example 4: Multi-Source RAG
print("\n" + "="*50)
print("Example 4: Multi-Source Information Retrieval")

multi_source_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    You are a research agent that combines multiple information sources.
    
    When answering questions:
    1. First check if you have the information from your training
    2. If current information needed, use Google Search
    3. Clearly distinguish between general knowledge and searched information
    4. Always cite sources for searched information
    """,
    tools=[google_search]
)

response = multi_source_agent.generate_content(
    "Compare the features of Python and JavaScript for web development"
)
print(response.text)

# Example 5: Citation-Focused RAG
print("\n" + "="*50)
print("Example 5: Citation-Focused Responses")

citation_agent = client.agentic.agents.create(
    model="gemini-2.0-flash-exp",
    instruction="""
    You provide answers with explicit citations.
    
    Format your responses as:
    
    Answer: [Your answer]
    
    Sources:
    1. [Source 1 with details]
    2. [Source 2 with details]
    
    Always include sources for factual claims.
    """
)

response = citation_agent.generate_content(
    "What is the capital of France and when was it established?"
)
print(response.text)
