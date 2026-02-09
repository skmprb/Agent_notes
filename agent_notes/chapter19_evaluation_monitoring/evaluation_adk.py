"""
Chapter 19: Evaluation and Monitoring - Google ADK Implementation
Minimal examples demonstrating ADK evaluation patterns.
"""

from google.adk.agents import Agent
from typing import Dict, List, Any
import json

# Example 1: Simple Agent for Testing
def create_test_agent():
    """Create simple agent for evaluation."""
    
    agent = Agent(
        model='gemini-2.0-flash',
        name='TestAgent',
        instruction="""
You are a helpful assistant that answers questions accurately and concisely.
Always provide clear, factual responses.
"""
    )
    
    return agent


# Example 2: Test File Structure
def create_test_file(output_path: str):
    """Create ADK test file structure."""
    
    test_data = {
        "turns": [
            {
                "user_query": "What is the capital of France?",
                "expected_response": "The capital of France is Paris.",
                "expected_tool_use": []
            },
            {
                "user_query": "Calculate 15 * 8",
                "expected_response": "120",
                "expected_tool_use": []
            }
        ]
    }
    
    with open(output_path, 'w') as f:
        json.dump(test_data, f, indent=2)
    
    print(f"Test file created: {output_path}")


# Example 3: Evalset File Structure
def create_evalset_file(output_path: str):
    """Create ADK evalset file structure."""
    
    evalset_data = {
        "evals": [
            {
                "session_id": "session_1",
                "turns": [
                    {
                        "user_query": "What is machine learning?",
                        "expected_response": "Machine learning is a subset of AI that enables systems to learn from data.",
                        "expected_tool_use": []
                    },
                    {
                        "user_query": "Give me an example",
                        "expected_response": "An example is email spam filtering.",
                        "expected_tool_use": []
                    }
                ]
            },
            {
                "session_id": "session_2",
                "turns": [
                    {
                        "user_query": "Explain neural networks",
                        "expected_response": "Neural networks are computing systems inspired by biological neural networks.",
                        "expected_tool_use": []
                    }
                ]
            }
        ]
    }
    
    with open(output_path, 'w') as f:
        json.dump(evalset_data, f, indent=2)
    
    print(f"Evalset file created: {output_path}")


# Example 4: Tool Use Test
def create_tool_use_test(output_path: str):
    """Create test file with expected tool usage."""
    
    test_data = {
        "turns": [
            {
                "user_query": "Search for information about Python",
                "expected_tool_use": [
                    {
                        "tool": "search",
                        "parameters": {
                            "query": "Python programming language"
                        }
                    }
                ],
                "expected_response": "Python is a high-level programming language."
            },
            {
                "user_query": "Calculate the square root of 144",
                "expected_tool_use": [
                    {
                        "tool": "calculator",
                        "parameters": {
                            "expression": "sqrt(144)"
                        }
                    }
                ],
                "expected_response": "The square root of 144 is 12."
            }
        ]
    }
    
    with open(output_path, 'w') as f:
        json.dump(test_data, f, indent=2)
    
    print(f"Tool use test created: {output_path}")


# Example 5: Evaluation Config
def create_eval_config(output_path: str):
    """Create evaluation configuration file."""
    
    config = {
        "evaluation_criteria": {
            "accuracy_threshold": 0.8,
            "latency_threshold_ms": 5000,
            "tool_use_validation": True
        },
        "metrics": [
            "accuracy",
            "latency",
            "tool_use_correctness",
            "response_quality"
        ],
        "reporting": {
            "detailed_output": True,
            "save_results": True,
            "output_format": "json"
        }
    }
    
    with open(output_path, 'w') as f:
        json.dump(config, f, indent=2)
    
    print(f"Eval config created: {output_path}")


# Example 6: Manual Evaluation Runner
class ManualEvaluator:
    """Manual evaluation runner for ADK agents."""
    
    def __init__(self, agent: Agent):
        self.agent = agent
        self.results = []
    
    def evaluate_turn(self, user_query: str, expected_response: str) -> Dict[str, Any]:
        """Evaluate single turn."""
        
        # Run agent
        actual_response = self.agent.run(user_query)
        
        # Simple evaluation (in production, use more sophisticated metrics)
        accuracy = self._calculate_accuracy(actual_response, expected_response)
        
        result = {
            "user_query": user_query,
            "expected_response": expected_response,
            "actual_response": actual_response,
            "accuracy": accuracy,
            "passed": accuracy > 0.7
        }
        
        self.results.append(result)
        return result
    
    def _calculate_accuracy(self, actual: str, expected: str) -> float:
        """Calculate simple word overlap accuracy."""
        actual_words = set(actual.lower().split())
        expected_words = set(expected.lower().split())
        
        if not expected_words:
            return 0.0
        
        overlap = actual_words & expected_words
        return len(overlap) / len(expected_words)
    
    def evaluate_test_file(self, test_file_path: str) -> Dict[str, Any]:
        """Evaluate agent against test file."""
        
        with open(test_file_path, 'r') as f:
            test_data = json.load(f)
        
        for turn in test_data.get("turns", []):
            self.evaluate_turn(
                turn["user_query"],
                turn["expected_response"]
            )
        
        return self.get_summary()
    
    def get_summary(self) -> Dict[str, Any]:
        """Get evaluation summary."""
        
        if not self.results:
            return {}
        
        total = len(self.results)
        passed = sum(1 for r in self.results if r["passed"])
        avg_accuracy = sum(r["accuracy"] for r in self.results) / total
        
        return {
            "total_tests": total,
            "passed": passed,
            "failed": total - passed,
            "pass_rate": passed / total,
            "average_accuracy": avg_accuracy
        }


# Example 7: Trajectory Validator
class TrajectoryValidator:
    """Validate agent tool usage trajectory."""
    
    @staticmethod
    def validate_tool_sequence(actual_tools: List[str], 
                              expected_tools: List[str]) -> Dict[str, Any]:
        """Validate tool usage sequence."""
        
        exact_match = actual_tools == expected_tools
        
        # Check if expected tools appear in order
        expected_idx = 0
        for tool in actual_tools:
            if expected_idx < len(expected_tools) and tool == expected_tools[expected_idx]:
                expected_idx += 1
        
        in_order_match = expected_idx == len(expected_tools)
        
        return {
            "exact_match": exact_match,
            "in_order_match": in_order_match,
            "expected_tools": expected_tools,
            "actual_tools": actual_tools,
            "matched_count": expected_idx
        }
    
    @staticmethod
    def validate_tool_parameters(actual_params: Dict[str, Any],
                                expected_params: Dict[str, Any]) -> Dict[str, Any]:
        """Validate tool parameters."""
        
        matches = {}
        mismatches = {}
        
        for key, expected_value in expected_params.items():
            actual_value = actual_params.get(key)
            
            if actual_value == expected_value:
                matches[key] = expected_value
            else:
                mismatches[key] = {
                    "expected": expected_value,
                    "actual": actual_value
                }
        
        return {
            "all_match": len(mismatches) == 0,
            "matches": matches,
            "mismatches": mismatches
        }


# Example 8: Performance Benchmarker
class PerformanceBenchmarker:
    """Benchmark agent performance."""
    
    def __init__(self, agent: Agent):
        self.agent = agent
        self.benchmarks = []
    
    def benchmark_query(self, query: str, iterations: int = 5) -> Dict[str, Any]:
        """Benchmark single query."""
        
        import time
        
        latencies = []
        responses = []
        
        for _ in range(iterations):
            start_time = time.time()
            response = self.agent.run(query)
            latency = time.time() - start_time
            
            latencies.append(latency)
            responses.append(response)
        
        result = {
            "query": query,
            "iterations": iterations,
            "mean_latency": sum(latencies) / len(latencies),
            "min_latency": min(latencies),
            "max_latency": max(latencies),
            "response_consistency": len(set(responses)) == 1
        }
        
        self.benchmarks.append(result)
        return result
    
    def get_summary(self) -> Dict[str, Any]:
        """Get benchmark summary."""
        
        if not self.benchmarks:
            return {}
        
        all_latencies = [b["mean_latency"] for b in self.benchmarks]
        
        return {
            "total_benchmarks": len(self.benchmarks),
            "overall_mean_latency": sum(all_latencies) / len(all_latencies),
            "fastest_query": min(all_latencies),
            "slowest_query": max(all_latencies)
        }


# Main execution
if __name__ == "__main__":
    print("Note: Set GOOGLE_API_KEY environment variable before running")
    print("Examples demonstrate ADK evaluation patterns\n")
    
    # Example 1: Create test files
    print("1. Creating Test Files:")
    create_test_file("test_agent.json")
    create_evalset_file("evalset.json")
    create_tool_use_test("tool_test.json")
    create_eval_config("eval_config.json")
    
    # Uncomment to run with valid API key:
    
    # Example 2: Manual evaluation
    # print("\n2. Manual Evaluation:")
    # agent = create_test_agent()
    # evaluator = ManualEvaluator(agent)
    # 
    # result = evaluator.evaluate_turn(
    #     "What is AI?",
    #     "AI is artificial intelligence"
    # )
    # print(f"Result: {json.dumps(result, indent=2)}")
    
    # Example 3: Evaluate test file
    # print("\n3. Evaluate Test File:")
    # summary = evaluator.evaluate_test_file("test_agent.json")
    # print(f"Summary: {json.dumps(summary, indent=2)}")
    
    # Example 4: Trajectory validation
    # print("\n4. Trajectory Validation:")
    # validator = TrajectoryValidator()
    # 
    # result = validator.validate_tool_sequence(
    #     actual_tools=["search", "analyze", "respond"],
    #     expected_tools=["search", "respond"]
    # )
    # print(f"Validation: {json.dumps(result, indent=2)}")
    
    # Example 5: Performance benchmarking
    # print("\n5. Performance Benchmarking:")
    # benchmarker = PerformanceBenchmarker(agent)
    # 
    # result = benchmarker.benchmark_query("What is Python?", iterations=3)
    # print(f"Benchmark: {json.dumps(result, indent=2)}")
    
    print("\nExamples defined. Set API key and uncomment to execute.")
    print("\nADK CLI Commands:")
    print("  adk eval agent.py evalset.json")
    print("  adk eval agent.py evalset.json --config eval_config.json")
    print("  adk web  # Launch web UI for interactive evaluation")
