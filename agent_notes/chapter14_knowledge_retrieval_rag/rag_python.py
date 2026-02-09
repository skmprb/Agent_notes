# Knowledge Retrieval (RAG) - Python Example
# Minimal implementation of core RAG concepts without heavy frameworks

import numpy as np
from typing import List, Tuple
import re

# Example 1: Simple Text Chunking
def chunk_text(text: str, chunk_size: int = 200, overlap: int = 20) -> List[str]:
    """Split text into overlapping chunks."""
    words = text.split()
    chunks = []
    
    for i in range(0, len(words), chunk_size - overlap):
        chunk = ' '.join(words[i:i + chunk_size])
        if chunk:
            chunks.append(chunk)
    
    return chunks

text = """
Retrieval-Augmented Generation (RAG) is a technique that enhances large language models 
by allowing them to access external knowledge. The process involves retrieving relevant 
information from a knowledge base and using it to generate more accurate responses.

RAG consists of two main components: a retriever that finds relevant documents, and a 
generator that produces the final response. This approach helps reduce hallucinations 
and provides verifiable sources for the information.
"""

chunks = chunk_text(text, chunk_size=50, overlap=10)
print("Example 1: Text Chunking")
print(f"Created {len(chunks)} chunks:")
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}: {chunk[:80]}...")

# Example 2: Simple Embedding (Simulated)
def simple_embedding(text: str) -> np.ndarray:
    """Create simple embedding based on word frequencies (for demonstration)."""
    # In real RAG, use OpenAI, Google, or sentence-transformers
    words = re.findall(r'\w+', text.lower())
    vocab = ['rag', 'retrieval', 'generation', 'knowledge', 'llm', 'model', 'information']
    
    # Count word occurrences
    embedding = np.array([words.count(word) for word in vocab], dtype=float)
    
    # Normalize
    norm = np.linalg.norm(embedding)
    if norm > 0:
        embedding = embedding / norm
    
    return embedding

print("\n" + "="*50)
print("Example 2: Simple Embeddings")

chunk_embeddings = [simple_embedding(chunk) for chunk in chunks]
print(f"Created {len(chunk_embeddings)} embeddings")
print(f"Embedding dimension: {len(chunk_embeddings[0])}")
print(f"Sample embedding: {chunk_embeddings[0]}")

# Example 3: Cosine Similarity Search
def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """Calculate cosine similarity between two vectors."""
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    return dot_product / (norm1 * norm2)

def search(query: str, chunks: List[str], embeddings: List[np.ndarray], top_k: int = 2) -> List[Tuple[str, float]]:
    """Search for most similar chunks to query."""
    query_embedding = simple_embedding(query)
    
    # Calculate similarities
    similarities = [
        (chunk, cosine_similarity(query_embedding, emb))
        for chunk, emb in zip(chunks, embeddings)
    ]
    
    # Sort by similarity
    similarities.sort(key=lambda x: x[1], reverse=True)
    
    return similarities[:top_k]

print("\n" + "="*50)
print("Example 3: Semantic Search")

query = "What is RAG and how does it work?"
results = search(query, chunks, chunk_embeddings, top_k=2)

print(f"\nQuery: {query}")
print(f"\nTop {len(results)} results:")
for i, (chunk, score) in enumerate(results):
    print(f"\n{i+1}. Similarity: {score:.3f}")
    print(f"   Text: {chunk[:100]}...")

# Example 4: Simple RAG Pipeline
def simple_rag(query: str, chunks: List[str], embeddings: List[np.ndarray]) -> str:
    """Complete RAG pipeline: retrieve and generate response."""
    # Step 1: Retrieve relevant chunks
    results = search(query, chunks, embeddings, top_k=2)
    
    # Step 2: Create context from retrieved chunks
    context = "\n\n".join([chunk for chunk, _ in results])
    
    # Step 3: Generate response (simulated - in real RAG, use LLM)
    response = f"""Based on the retrieved information:

Context:
{context}

Answer: {results[0][0][:150]}...

(In a real RAG system, an LLM would generate a natural language response using this context)
"""
    
    return response

print("\n" + "="*50)
print("Example 4: Complete RAG Pipeline")

query = "How does RAG reduce hallucinations?"
response = simple_rag(query, chunks, chunk_embeddings)
print(f"\nQuery: {query}")
print(f"\n{response}")

# Example 5: Metadata Filtering
class Document:
    def __init__(self, content: str, metadata: dict):
        self.content = content
        self.metadata = metadata
        self.embedding = simple_embedding(content)

def search_with_filter(query: str, documents: List[Document], 
                       metadata_filter: dict = None, top_k: int = 2) -> List[Tuple[Document, float]]:
    """Search with metadata filtering."""
    query_embedding = simple_embedding(query)
    
    # Filter documents by metadata
    filtered_docs = documents
    if metadata_filter:
        filtered_docs = [
            doc for doc in documents
            if all(doc.metadata.get(k) == v for k, v in metadata_filter.items())
        ]
    
    # Calculate similarities
    similarities = [
        (doc, cosine_similarity(query_embedding, doc.embedding))
        for doc in filtered_docs
    ]
    
    # Sort and return top-k
    similarities.sort(key=lambda x: x[1], reverse=True)
    return similarities[:top_k]

print("\n" + "="*50)
print("Example 5: Metadata Filtering")

documents = [
    Document("2024 refund policy: 30 days", {"year": 2024, "type": "policy"}),
    Document("2023 refund policy: 14 days", {"year": 2023, "type": "policy"}),
    Document("Shipping takes 5-7 days", {"year": 2024, "type": "shipping"})
]

results = search_with_filter("refund policy", documents, metadata_filter={"year": 2024})

print(f"\nQuery: refund policy (filtered by year=2024)")
print(f"\nResults:")
for doc, score in results:
    print(f"- {doc.content} (score: {score:.3f}, metadata: {doc.metadata})")
