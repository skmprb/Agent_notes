"""
Chapter 19: Evaluation and Monitoring - LLM-as-a-Judge Implementation
Minimal example using Google Gemini for quality evaluation.
"""

import google.generativeai as genai
import os
import json
import logging
from typing import Optional, Dict, Any

# Configuration
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Example 1: LLM-as-a-Judge for Survey Quality
SURVEY_QUALITY_RUBRIC = """
You are an expert survey methodologist. Evaluate the quality of survey questions.

Score from 1 to 5 for each criterion:

1. **Clarity & Precision** (1=vague, 5=perfectly clear)
2. **Neutrality & Bias** (1=highly biased, 5=completely neutral)
3. **Relevance & Focus** (1=irrelevant, 5=highly relevant)
4. **Completeness** (1=missing info, 5=complete context)
5. **Appropriateness** (1=wrong audience, 5=perfectly tailored)

Output JSON format:
{
  "overall_score": 1-5,
  "rationale": "summary",
  "detailed_feedback": ["point1", "point2", ...],
  "concerns": ["concern1", ...],
  "recommended_action": "action"
}
"""


class LLMJudge:
    """LLM-as-a-Judge evaluator."""
    
    def __init__(self, model_name: str = 'gemini-1.5-flash', temperature: float = 0.2):
        """Initialize LLM judge."""
        try:
            genai.configure(api_key=os.environ["GOOGLE_API_KEY"])
            self.model = genai.GenerativeModel(model_name)
            self.temperature = temperature
        except KeyError:
            logging.error("GOOGLE_API_KEY environment variable not set")
            raise
    
    def evaluate(self, content: str, rubric: str) -> Optional[Dict[str, Any]]:
        """Evaluate content using rubric."""
        
        prompt = f"""{rubric}

Content to Evaluate:
{content}
"""
        
        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=self.temperature,
                    response_mime_type="application/json"
                )
            )
            
            if not response.parts:
                logging.error(f"Empty response. Safety ratings: {response.prompt_feedback.safety_ratings}")
                return None
            
            return json.loads(response.text)
        
        except json.JSONDecodeError:
            logging.error(f"Failed to decode JSON: {response.text}")
            return None
        except Exception as e:
            logging.error(f"Evaluation error: {e}")
            return None


# Example 2: Helpfulness Evaluator
HELPFULNESS_RUBRIC = """
You are an AI response quality evaluator. Assess the helpfulness of responses.

Evaluate on:
1. **Relevance** (1-5): How well does it address the query?
2. **Completeness** (1-5): Does it fully answer the question?
3. **Clarity** (1-5): Is it easy to understand?
4. **Accuracy** (1-5): Is the information correct?
5. **Usefulness** (1-5): Is it practically helpful?

Output JSON:
{
  "overall_score": 1-5,
  "dimension_scores": {
    "relevance": 1-5,
    "completeness": 1-5,
    "clarity": 1-5,
    "accuracy": 1-5,
    "usefulness": 1-5
  },
  "rationale": "explanation",
  "strengths": ["strength1", ...],
  "weaknesses": ["weakness1", ...]
}
"""


class HelpfulnessEvaluator:
    """Evaluate response helpfulness."""
    
    def __init__(self):
        self.judge = LLMJudge()
    
    def evaluate_response(self, query: str, response: str) -> Optional[Dict[str, Any]]:
        """Evaluate response helpfulness."""
        
        content = f"""
Query: {query}

Response: {response}
"""
        
        return self.judge.evaluate(content, HELPFULNESS_RUBRIC)


# Example 3: Code Quality Evaluator
CODE_QUALITY_RUBRIC = """
You are a code review expert. Evaluate code quality.

Criteria:
1. **Correctness** (1-5): Does it work correctly?
2. **Readability** (1-5): Is it easy to understand?
3. **Efficiency** (1-5): Is it performant?
4. **Best Practices** (1-5): Follows conventions?
5. **Maintainability** (1-5): Easy to modify?

Output JSON:
{
  "overall_score": 1-5,
  "dimension_scores": {
    "correctness": 1-5,
    "readability": 1-5,
    "efficiency": 1-5,
    "best_practices": 1-5,
    "maintainability": 1-5
  },
  "rationale": "summary",
  "issues": ["issue1", ...],
  "suggestions": ["suggestion1", ...]
}
"""


class CodeQualityEvaluator:
    """Evaluate code quality."""
    
    def __init__(self):
        self.judge = LLMJudge()
    
    def evaluate_code(self, code: str, context: str = "") -> Optional[Dict[str, Any]]:
        """Evaluate code quality."""
        
        content = f"""
Context: {context}

Code:
```
{code}
```
"""
        
        return self.judge.evaluate(content, CODE_QUALITY_RUBRIC)


# Example 4: Multi-Criteria Evaluator
class MultiCriteriaEvaluator:
    """Evaluate content on multiple criteria."""
    
    def __init__(self):
        self.judge = LLMJudge()
    
    def evaluate(self, content: str, criteria: Dict[str, str]) -> Dict[str, Any]:
        """Evaluate content on multiple criteria."""
        
        results = {}
        
        for criterion_name, criterion_desc in criteria.items():
            rubric = f"""
Evaluate the following content on: {criterion_name}

Description: {criterion_desc}

Score from 1-5 and provide rationale.

Output JSON:
{{
  "score": 1-5,
  "rationale": "explanation"
}}
"""
            
            result = self.judge.evaluate(content, rubric)
            if result:
                results[criterion_name] = result
        
        # Calculate overall score
        if results:
            overall_score = sum(r.get("score", 0) for r in results.values()) / len(results)
            results["overall_score"] = overall_score
        
        return results


# Example 5: Batch Evaluator
class BatchEvaluator:
    """Evaluate multiple items in batch."""
    
    def __init__(self, rubric: str):
        self.judge = LLMJudge()
        self.rubric = rubric
    
    def evaluate_batch(self, items: list[str]) -> list[Dict[str, Any]]:
        """Evaluate batch of items."""
        
        results = []
        
        for i, item in enumerate(items):
            logging.info(f"Evaluating item {i+1}/{len(items)}")
            result = self.judge.evaluate(item, self.rubric)
            
            if result:
                result["item_index"] = i
                results.append(result)
        
        return results
    
    def get_summary(self, results: list[Dict[str, Any]]) -> Dict[str, Any]:
        """Get summary statistics from batch results."""
        
        if not results:
            return {}
        
        scores = [r.get("overall_score", 0) for r in results]
        
        return {
            "count": len(results),
            "mean_score": sum(scores) / len(scores),
            "min_score": min(scores),
            "max_score": max(scores),
            "pass_rate": sum(1 for s in scores if s >= 3) / len(scores)
        }


# Main execution
if __name__ == "__main__":
    print("Note: Set GOOGLE_API_KEY environment variable before running")
    print("Examples demonstrate LLM-as-a-Judge patterns\n")
    
    # Uncomment to run with valid API key:
    
    # Example 1: Survey quality evaluation
    # print("1. Survey Quality Evaluation:")
    # judge = LLMJudge()
    # 
    # good_question = """
    # To what extent do you agree that current data privacy laws 
    # adequately protect consumer information?
    # (Scale: Strongly Disagree to Strongly Agree)
    # """
    # 
    # result = judge.evaluate(good_question, SURVEY_QUALITY_RUBRIC)
    # if result:
    #     print(json.dumps(result, indent=2))
    
    # Example 2: Helpfulness evaluation
    # print("\n2. Helpfulness Evaluation:")
    # evaluator = HelpfulnessEvaluator()
    # 
    # query = "How do I sort a list in Python?"
    # response = "Use the sorted() function or list.sort() method."
    # 
    # result = evaluator.evaluate_response(query, response)
    # if result:
    #     print(f"Overall score: {result['overall_score']}")
    #     print(f"Rationale: {result['rationale']}")
    
    # Example 3: Code quality evaluation
    # print("\n3. Code Quality Evaluation:")
    # code_evaluator = CodeQualityEvaluator()
    # 
    # code = """
    # def factorial(n):
    #     if n <= 1:
    #         return 1
    #     return n * factorial(n - 1)
    # """
    # 
    # result = code_evaluator.evaluate_code(code, "Calculate factorial")
    # if result:
    #     print(f"Overall score: {result['overall_score']}")
    #     print(f"Issues: {result.get('issues', [])}")
    
    # Example 4: Multi-criteria evaluation
    # print("\n4. Multi-Criteria Evaluation:")
    # multi_eval = MultiCriteriaEvaluator()
    # 
    # criteria = {
    #     "clarity": "Is the content clear and easy to understand?",
    #     "accuracy": "Is the information factually correct?",
    #     "completeness": "Does it cover all necessary aspects?"
    # }
    # 
    # content = "Python is a programming language used for web development."
    # results = multi_eval.evaluate(content, criteria)
    # print(f"Overall score: {results.get('overall_score', 0):.2f}")
    
    # Example 5: Batch evaluation
    # print("\n5. Batch Evaluation:")
    # batch_eval = BatchEvaluator(HELPFULNESS_RUBRIC)
    # 
    # items = [
    #     "Query: What is AI?\nResponse: AI is artificial intelligence.",
    #     "Query: Explain ML\nResponse: ML is machine learning.",
    # ]
    # 
    # results = batch_eval.evaluate_batch(items)
    # summary = batch_eval.get_summary(results)
    # print(f"Summary: {json.dumps(summary, indent=2)}")
    
    print("Examples defined. Set API key and uncomment to execute.")
