# Knowledge Retrieval (RAG) - LangChain Example
# Minimal implementation with document loading, chunking, and retrieval

from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
import os

# Initialize
llm = ChatOpenAI(model="gpt-4", temperature=0, api_key=os.getenv("OPENAI_API_KEY"))
embeddings = OpenAIEmbeddings(api_key=os.getenv("OPENAI_API_KEY"))

# Example 1: Basic RAG Pipeline
print("Example 1: Basic RAG Pipeline")

# Create sample document
with open("sample_doc.txt", "w") as f:
    f.write("""
    Company Refund Policy:
    Customers can request refunds within 30 days of purchase.
    Refunds are processed within 7 business days.
    Contact support@company.com for refund requests.
    
    Shipping Policy:
    Standard shipping takes 5-7 business days.
    Express shipping available for additional fee.
    Free shipping on orders over $50.
    """)

# Load and chunk
loader = TextLoader("sample_doc.txt")
documents = loader.load()

splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=20)
chunks = splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks")

# Create vector store
vectorstore = Chroma.from_documents(chunks, embeddings, persist_directory="./chroma_db")

# Create retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

# Query
query = "What is the refund policy?"
relevant_docs = retriever.get_relevant_documents(query)

print(f"\nQuery: {query}")
print(f"Retrieved {len(relevant_docs)} chunks:")
for i, doc in enumerate(relevant_docs):
    print(f"\nChunk {i+1}: {doc.page_content[:100]}...")

# Example 2: RAG with QA Chain
print("\n" + "="*50)
print("Example 2: RAG with QA Chain")

template = """Use the following context to answer the question.
If you don't know, say "I don't know." Don't make up information.

Context: {context}

Question: {question}

Answer:"""

prompt = PromptTemplate(template=template, input_variables=["context", "question"])

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    return_source_documents=True,
    chain_type_kwargs={"prompt": prompt}
)

result = qa_chain({"query": "How long does shipping take?"})
print(f"\nQuestion: {result['query']}")
print(f"Answer: {result['result']}")
print(f"\nSources: {len(result['source_documents'])} documents")

# Example 3: RAG with Metadata Filtering
print("\n" + "="*50)
print("Example 3: Metadata Filtering")

# Add documents with metadata
docs_with_metadata = [
    {"content": "2024 Policy: Refunds within 30 days", "year": 2024, "type": "policy"},
    {"content": "2023 Policy: Refunds within 14 days", "year": 2023, "type": "policy"},
    {"content": "Shipping info: 5-7 days standard", "year": 2024, "type": "shipping"}
]

from langchain.schema import Document

docs = [
    Document(page_content=d["content"], metadata={"year": d["year"], "type": d["type"]})
    for d in docs_with_metadata
]

vectorstore2 = Chroma.from_documents(docs, embeddings, persist_directory="./chroma_db2")

# Retrieve with filter
retriever_filtered = vectorstore2.as_retriever(
    search_kwargs={"k": 2, "filter": {"year": 2024}}
)

results = retriever_filtered.get_relevant_documents("refund policy")
print(f"\nFiltered results (year=2024):")
for doc in results:
    print(f"- {doc.page_content} (metadata: {doc.metadata})")

# Cleanup
os.remove("sample_doc.txt")
