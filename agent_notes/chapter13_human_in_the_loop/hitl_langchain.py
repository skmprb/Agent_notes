# Human-in-the-Loop - LangChain Example
# Minimal implementation using HumanInputRun tool and approval workflow

from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import os

llm = ChatOpenAI(model="gpt-4", temperature=0.7, api_key=os.getenv("OPENAI_API_KEY"))

# Example 1: Human Input Tool for Uncertain Decisions
def create_hitl_agent():
    """Agent that asks humans when uncertain."""
    
    def human_input(prompt: str) -> str:
        """Get input from human."""
        print(f"\n🤔 AI needs human input:")
        return input(f"{prompt}\nYour response: ")
    
    human_tool = Tool(
        name="ask_human",
        func=human_input,
        description="Ask human for guidance when uncertain or task requires human judgment"
    )
    
    return human_tool

print("Example 1: Human Input Tool")
human_tool = create_hitl_agent()

# Simulate agent using human input
response = human_tool.run("Should we approve this $50,000 transaction?")
print(f"✓ Human response: {response}")

# Example 2: Approval Chain
def create_approval_chain(llm):
    """Chain that requires human approval before finalizing."""
    
    prompt = PromptTemplate(
        input_variables=["task"],
        template="Generate a professional response for: {task}"
    )
    
    chain = LLMChain(llm=llm, prompt=prompt)
    
    def run_with_approval(task: str) -> str:
        # AI generates output
        output = chain.run(task)
        print(f"\n📝 AI Generated:\n{output}\n")
        
        # Human approval
        approval = input("Approve? (y/n): ").strip().lower()
        
        if approval != 'y':
            feedback = input("Feedback for revision: ")
            # Refine with feedback
            refined_prompt = f"{task}\n\nPrevious attempt:\n{output}\n\nFeedback: {feedback}\n\nRevised response:"
            output = chain.run(refined_prompt)
            print(f"\n✓ Revised:\n{output}")
        else:
            print("✓ Approved")
        
        return output
    
    return run_with_approval

print("\n" + "="*50)
print("Example 2: Approval Chain")
approval_chain = create_approval_chain(llm)
final = approval_chain("Write a customer apology email")

# Example 3: Confidence-Based Escalation
def confidence_based_agent(llm, confidence_threshold=0.7):
    """Agent that escalates low-confidence decisions."""
    
    prompt = PromptTemplate(
        input_variables=["query"],
        template="""Answer this query and rate your confidence (0.0-1.0).

Query: {query}

Format:
Answer: [your answer]
Confidence: [0.0-1.0]"""
    )
    
    chain = LLMChain(llm=llm, prompt=prompt)
    
    def process(query: str) -> str:
        response = chain.run(query)
        
        # Parse confidence
        try:
            confidence_line = [l for l in response.split('\n') if 'Confidence:' in l][0]
            confidence = float(confidence_line.split(':')[1].strip())
        except:
            confidence = 0.5
        
        print(f"\nAI Confidence: {confidence:.2f}")
        
        if confidence < confidence_threshold:
            print("🚨 Low confidence - escalating to human")
            human_answer = input(f"Query: {query}\nYour answer: ")
            return human_answer
        
        print("✓ AI handled autonomously")
        return response
    
    return process

print("\n" + "="*50)
print("Example 3: Confidence-Based Escalation")
agent = confidence_based_agent(llm)
result = agent("What is the capital of obscure country Tuvalu?")
print(f"Final answer: {result}")
