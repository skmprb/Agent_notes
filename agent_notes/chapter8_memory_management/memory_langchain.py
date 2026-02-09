"""
Memory Management Pattern Example - Chapter 8 (LangChain)
Demonstrates ChatMessageHistory and ConversationBufferMemory
"""

from langchain.memory import ChatMessageHistory, ConversationBufferMemory
from langchain_openai import OpenAI, ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
)

# ============================================================================
# Example 1: Manual Memory Management with ChatMessageHistory
# ============================================================================

print("="*60)
print("Example 1: Manual Memory Management")
print("="*60)

# Initialize the history object
history = ChatMessageHistory()

# Add user and AI messages
history.add_user_message("I'm heading to New York next week.")
history.add_ai_message("Great! It's a fantastic city.")
history.add_user_message("What should I visit?")
history.add_ai_message("You should definitely check out Central Park and the Statue of Liberty.")

# Access the list of messages
print("\nConversation History:")
for msg in history.messages:
    print(f"  {msg.type}: {msg.content}")

# ============================================================================
# Example 2: Automated Memory with ConversationBufferMemory (LLM)
# ============================================================================

print("\n" + "="*60)
print("Example 2: ConversationBufferMemory with LLM")
print("="*60)

# Initialize memory
memory = ConversationBufferMemory()

# Save a conversation turn
memory.save_context(
    {"input": "What's the weather like?"},
    {"output": "It's sunny today."}
)
memory.save_context(
    {"input": "Should I bring an umbrella?"},
    {"output": "No, you won't need one today."}
)

# Load the memory as a string
print("\nMemory Variables:")
print(memory.load_memory_variables({}))

# ============================================================================
# Example 3: ConversationBufferMemory in LLMChain
# ============================================================================

print("\n" + "="*60)
print("Example 3: Memory Integration with LLMChain")
print("="*60)

# 1. Define LLM and Prompt
llm = OpenAI(temperature=0)
template = """You are a helpful travel agent.

Previous conversation:
{history}

New question: {question}
Response:"""
prompt = PromptTemplate.from_template(template)

# 2. Configure Memory
memory_chain = ConversationBufferMemory(memory_key="history")

# 3. Build the Chain
conversation = LLMChain(llm=llm, prompt=prompt, memory=memory_chain)

# 4. Run the Conversation
print("\nConversation with Memory:")
response1 = conversation.predict(question="I want to book a flight.")
print(f"User: I want to book a flight.")
print(f"Agent: {response1}")

response2 = conversation.predict(question="My name is Sam, by the way.")
print(f"\nUser: My name is Sam, by the way.")
print(f"Agent: {response2}")

response3 = conversation.predict(question="What was my name again?")
print(f"\nUser: What was my name again?")
print(f"Agent: {response3}")

# ============================================================================
# Example 4: ConversationBufferMemory with Chat Model
# ============================================================================

print("\n" + "="*60)
print("Example 4: Memory with Chat Model (return_messages=True)")
print("="*60)

# 1. Define Chat Model and Prompt
chat_llm = ChatOpenAI()
chat_prompt = ChatPromptTemplate(
    messages=[
        SystemMessagePromptTemplate.from_template("You are a friendly assistant."),
        MessagesPlaceholder(variable_name="chat_history"),
        HumanMessagePromptTemplate.from_template("{question}")
    ]
)

# 2. Configure Memory with return_messages=True
chat_memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True  # Essential for chat models
)

# 3. Build the Chain
chat_conversation = LLMChain(llm=chat_llm, prompt=chat_prompt, memory=chat_memory)

# 4. Run the Conversation
print("\nChat Conversation with Memory:")
response1 = chat_conversation.predict(question="Hi, I'm Jane.")
print(f"User: Hi, I'm Jane.")
print(f"Agent: {response1}")

response2 = chat_conversation.predict(question="Do you remember my name?")
print(f"\nUser: Do you remember my name?")
print(f"Agent: {response2}")

# ============================================================================
# Summary
# ============================================================================

print("\n" + "="*60)
print("LangChain Memory Management Examples Completed")
print("="*60)
print("\nKey Concepts Demonstrated:")
print("1. Manual memory with ChatMessageHistory")
print("2. Automated memory with ConversationBufferMemory")
print("3. Memory integration in LLMChain")
print("4. Chat model memory with return_messages=True")
print("\nMemory Parameters:")
print("- memory_key: Variable name in prompt for history")
print("- return_messages: False (string) for LLMs, True (list) for Chat Models")
