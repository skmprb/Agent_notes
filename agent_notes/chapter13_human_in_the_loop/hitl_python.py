# Human-in-the-Loop - Python Example
# Minimal implementation of confidence-based escalation and approval workflow

import random
from typing import Dict, Any

# Example 1: Confidence-Based Escalation
class AIAgent:
    def process(self, input_data: str) -> Dict[str, Any]:
        """Simulate AI processing with confidence score."""
        # Simulated AI decision
        confidence = random.uniform(0.5, 1.0)
        result = f"AI processed: {input_data}"
        
        return {
            "result": result,
            "confidence": confidence,
            "input": input_data
        }

def request_human_review(input_data: str, ai_result: Dict) -> Dict[str, Any]:
    """Simulate human review."""
    print(f"\n🚨 ESCALATED TO HUMAN")
    print(f"Input: {input_data}")
    print(f"AI Result: {ai_result['result']}")
    print(f"AI Confidence: {ai_result['confidence']:.2f}")
    
    # Simulate human decision
    human_decision = input("Human decision (or press Enter to accept AI): ").strip()
    
    return {
        "result": human_decision if human_decision else ai_result['result'],
        "confidence": 1.0,
        "reviewed_by": "human"
    }

def process_with_hitl(input_data: str, confidence_threshold: float = 0.8) -> Dict:
    """Process with human-in-the-loop escalation."""
    agent = AIAgent()
    result = agent.process(input_data)
    
    if result['confidence'] < confidence_threshold:
        result = request_human_review(input_data, result)
    else:
        print(f"✓ AI handled autonomously (confidence: {result['confidence']:.2f})")
    
    return result

print("Example 1: Confidence-Based Escalation")
for i in range(3):
    result = process_with_hitl(f"Task {i+1}")
    print(f"Final: {result['result']}\n")

# Example 2: Approval Workflow
def approval_workflow(task: str) -> str:
    """AI generates output, human approves or provides feedback."""
    agent = AIAgent()
    
    # AI generates output
    output = agent.process(task)
    print(f"\n📝 AI Output: {output['result']}")
    
    # Human approval
    approved = input("Approve? (y/n): ").strip().lower()
    
    if approved != 'y':
        feedback = input("Feedback for revision: ").strip()
        # AI refines with feedback
        refined = agent.process(f"{task} (Feedback: {feedback})")
        print(f"✓ Refined: {refined['result']}")
        return refined['result']
    
    print("✓ Approved")
    return output['result']

print("\n" + "="*50)
print("Example 2: Approval Workflow")
final_output = approval_workflow("Generate marketing copy")

# Example 3: Human Feedback Collection
class FeedbackStore:
    def __init__(self):
        self.feedback = []
    
    def collect(self, output_id: str, rating: int, comments: str):
        """Collect human feedback on AI output."""
        self.feedback.append({
            "output_id": output_id,
            "rating": rating,
            "comments": comments
        })
        print(f"✓ Feedback saved: {rating}/5 stars")
    
    def get_average_rating(self) -> float:
        if not self.feedback:
            return 0.0
        return sum(f['rating'] for f in self.feedback) / len(self.feedback)

print("\n" + "="*50)
print("Example 3: Feedback Collection")
store = FeedbackStore()

# Simulate AI outputs and human feedback
for i in range(3):
    output_id = f"output_{i+1}"
    rating = int(input(f"Rate output {i+1} (1-5): "))
    comments = input("Comments: ").strip()
    store.collect(output_id, rating, comments)

print(f"\nAverage rating: {store.get_average_rating():.1f}/5")
