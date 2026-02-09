"""
Chapter 19: Evaluation and Monitoring - Python Implementation
Minimal examples demonstrating core evaluation and monitoring patterns.
"""

import time
import json
from typing import Dict, List, Any, Callable
from collections import defaultdict

# Example 1: Basic Response Accuracy Evaluation
def evaluate_response_accuracy(agent_output: str, expected_output: str) -> float:
    """Calculate simple accuracy score (exact match)."""
    return 1.0 if agent_output.strip().lower() == expected_output.strip().lower() else 0.0


def evaluate_semantic_similarity(agent_output: str, expected_output: str) -> float:
    """Calculate semantic similarity using word overlap (simplified)."""
    agent_words = set(agent_output.lower().split())
    expected_words = set(expected_output.lower().split())
    
    if not expected_words:
        return 0.0
    
    intersection = agent_words & expected_words
    return len(intersection) / len(expected_words)


# Example 2: Latency Monitoring
class LatencyMonitor:
    """Monitor execution latency of agent actions."""
    
    def __init__(self):
        self.latencies = []
    
    def monitor(self, func: Callable, *args, **kwargs) -> tuple[Any, float]:
        """Execute function and measure latency."""
        start_time = time.time()
        result = func(*args, **kwargs)
        latency = time.time() - start_time
        
        self.latencies.append({
            "function": func.__name__,
            "latency": latency,
            "timestamp": time.time()
        })
        
        return result, latency
    
    def get_stats(self) -> Dict[str, float]:
        """Get latency statistics."""
        if not self.latencies:
            return {}
        
        latency_values = [l["latency"] for l in self.latencies]
        return {
            "count": len(latency_values),
            "mean": sum(latency_values) / len(latency_values),
            "min": min(latency_values),
            "max": max(latency_values),
            "p95": sorted(latency_values)[int(len(latency_values) * 0.95)]
        }


# Example 3: Token Usage Tracking
class TokenUsageMonitor:
    """Monitor token usage for LLM interactions."""
    
    def __init__(self):
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.interactions = []
    
    def record_interaction(self, prompt: str, response: str, 
                          input_tokens: int = None, output_tokens: int = None):
        """Record token usage for interaction."""
        # Use provided tokens or estimate
        if input_tokens is None:
            input_tokens = len(prompt.split())  # Simplified
        if output_tokens is None:
            output_tokens = len(response.split())  # Simplified
        
        self.total_input_tokens += input_tokens
        self.total_output_tokens += output_tokens
        
        self.interactions.append({
            "input_tokens": input_tokens,
            "output_tokens": output_tokens,
            "total_tokens": input_tokens + output_tokens,
            "timestamp": time.time()
        })
    
    def get_totals(self) -> Dict[str, int]:
        """Get total token counts."""
        return {
            "input_tokens": self.total_input_tokens,
            "output_tokens": self.total_output_tokens,
            "total_tokens": self.total_input_tokens + self.total_output_tokens,
            "interactions": len(self.interactions)
        }
    
    def estimate_cost(self, input_cost_per_1k: float = 0.01, 
                     output_cost_per_1k: float = 0.03) -> float:
        """Estimate cost based on token usage."""
        input_cost = (self.total_input_tokens / 1000) * input_cost_per_1k
        output_cost = (self.total_output_tokens / 1000) * output_cost_per_1k
        return input_cost + output_cost


# Example 4: Trajectory Comparison
class TrajectoryEvaluator:
    """Evaluate agent trajectories against expected paths."""
    
    @staticmethod
    def exact_match(actual: List[str], expected: List[str]) -> Dict[str, Any]:
        """Check for exact sequence match."""
        match = actual == expected
        return {
            "match": match,
            "score": 1.0 if match else 0.0,
            "method": "exact"
        }
    
    @staticmethod
    def in_order_match(actual: List[str], expected: List[str]) -> Dict[str, Any]:
        """Check if expected actions appear in order (extras allowed)."""
        expected_idx = 0
        
        for action in actual:
            if expected_idx < len(expected) and action == expected[expected_idx]:
                expected_idx += 1
        
        match = expected_idx == len(expected)
        score = expected_idx / len(expected) if expected else 0.0
        
        return {
            "match": match,
            "score": score,
            "matched_count": expected_idx,
            "method": "in_order"
        }
    
    @staticmethod
    def any_order_match(actual: List[str], expected: List[str]) -> Dict[str, Any]:
        """Check if all expected actions present (any order)."""
        expected_set = set(expected)
        actual_set = set(actual)
        matched = expected_set & actual_set
        
        match = expected_set.issubset(actual_set)
        score = len(matched) / len(expected_set) if expected_set else 0.0
        
        return {
            "match": match,
            "score": score,
            "matched_actions": list(matched),
            "method": "any_order"
        }
    
    @staticmethod
    def precision_recall(actual: List[str], expected: List[str]) -> Dict[str, Any]:
        """Calculate precision and recall."""
        expected_set = set(expected)
        actual_set = set(actual)
        matched = expected_set & actual_set
        
        precision = len(matched) / len(actual_set) if actual_set else 0.0
        recall = len(matched) / len(expected_set) if expected_set else 0.0
        f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
        
        return {
            "precision": precision,
            "recall": recall,
            "f1_score": f1,
            "method": "precision_recall"
        }


# Example 5: Performance Metrics Tracker
class PerformanceTracker:
    """Track comprehensive performance metrics."""
    
    def __init__(self):
        self.metrics = defaultdict(list)
    
    def record_metric(self, metric_name: str, value: float, metadata: Dict = None):
        """Record a metric value."""
        self.metrics[metric_name].append({
            "value": value,
            "timestamp": time.time(),
            "metadata": metadata or {}
        })
    
    def record_task(self, task_id: str, success: bool, latency: float, 
                   accuracy: float = None):
        """Record task execution metrics."""
        self.record_metric("success_rate", 1.0 if success else 0.0, 
                          {"task_id": task_id})
        self.record_metric("latency", latency, {"task_id": task_id})
        
        if accuracy is not None:
            self.record_metric("accuracy", accuracy, {"task_id": task_id})
    
    def get_summary(self) -> Dict[str, Dict[str, float]]:
        """Get summary statistics for all metrics."""
        summary = {}
        
        for metric_name, values in self.metrics.items():
            metric_values = [v["value"] for v in values]
            
            if metric_values:
                summary[metric_name] = {
                    "count": len(metric_values),
                    "mean": sum(metric_values) / len(metric_values),
                    "min": min(metric_values),
                    "max": max(metric_values)
                }
        
        return summary


# Example 6: Drift Detection
class DriftDetector:
    """Detect performance drift over time."""
    
    def __init__(self, window_size: int = 100, threshold: float = 0.1):
        self.window_size = window_size
        self.threshold = threshold
        self.baseline_metrics = []
        self.current_metrics = []
    
    def set_baseline(self, metrics: List[float]):
        """Set baseline performance metrics."""
        self.baseline_metrics = metrics[-self.window_size:]
    
    def add_metric(self, value: float):
        """Add new metric value."""
        self.current_metrics.append(value)
        
        # Keep only recent window
        if len(self.current_metrics) > self.window_size:
            self.current_metrics.pop(0)
    
    def detect_drift(self) -> Dict[str, Any]:
        """Detect if drift has occurred."""
        if not self.baseline_metrics or not self.current_metrics:
            return {"drift_detected": False, "reason": "Insufficient data"}
        
        baseline_mean = sum(self.baseline_metrics) / len(self.baseline_metrics)
        current_mean = sum(self.current_metrics) / len(self.current_metrics)
        
        drift_magnitude = abs(current_mean - baseline_mean) / baseline_mean
        drift_detected = drift_magnitude > self.threshold
        
        return {
            "drift_detected": drift_detected,
            "baseline_mean": baseline_mean,
            "current_mean": current_mean,
            "drift_magnitude": drift_magnitude,
            "threshold": self.threshold
        }


# Example 7: Anomaly Detection
class AnomalyDetector:
    """Detect anomalous agent behavior."""
    
    def __init__(self, z_score_threshold: float = 3.0):
        self.z_score_threshold = z_score_threshold
        self.history = []
    
    def add_observation(self, value: float):
        """Add observation to history."""
        self.history.append(value)
    
    def is_anomaly(self, value: float) -> Dict[str, Any]:
        """Check if value is anomalous."""
        if len(self.history) < 2:
            return {"is_anomaly": False, "reason": "Insufficient history"}
        
        mean = sum(self.history) / len(self.history)
        variance = sum((x - mean) ** 2 for x in self.history) / len(self.history)
        std_dev = variance ** 0.5
        
        if std_dev == 0:
            return {"is_anomaly": False, "reason": "Zero variance"}
        
        z_score = abs(value - mean) / std_dev
        is_anomaly = z_score > self.z_score_threshold
        
        return {
            "is_anomaly": is_anomaly,
            "z_score": z_score,
            "threshold": self.z_score_threshold,
            "mean": mean,
            "std_dev": std_dev
        }


# Example 8: Comprehensive Evaluation Suite
class AgentEvaluationSuite:
    """Comprehensive evaluation suite for agents."""
    
    def __init__(self):
        self.latency_monitor = LatencyMonitor()
        self.token_monitor = TokenUsageMonitor()
        self.performance_tracker = PerformanceTracker()
        self.drift_detector = DriftDetector()
        self.anomaly_detector = AnomalyDetector()
    
    def evaluate_response(self, agent_output: str, expected_output: str,
                         prompt: str, latency: float) -> Dict[str, Any]:
        """Comprehensive response evaluation."""
        
        # Accuracy evaluation
        exact_accuracy = evaluate_response_accuracy(agent_output, expected_output)
        semantic_similarity = evaluate_semantic_similarity(agent_output, expected_output)
        
        # Record metrics
        self.token_monitor.record_interaction(prompt, agent_output)
        self.performance_tracker.record_task(
            task_id=f"task_{time.time()}",
            success=exact_accuracy > 0.5,
            latency=latency,
            accuracy=semantic_similarity
        )
        
        # Drift and anomaly detection
        self.drift_detector.add_metric(semantic_similarity)
        drift_result = self.drift_detector.detect_drift()
        
        anomaly_result = self.anomaly_detector.is_anomaly(latency)
        self.anomaly_detector.add_observation(latency)
        
        return {
            "accuracy": {
                "exact_match": exact_accuracy,
                "semantic_similarity": semantic_similarity
            },
            "latency": latency,
            "drift": drift_result,
            "anomaly": anomaly_result
        }
    
    def get_report(self) -> Dict[str, Any]:
        """Generate comprehensive evaluation report."""
        return {
            "latency_stats": self.latency_monitor.get_stats(),
            "token_usage": self.token_monitor.get_totals(),
            "estimated_cost": self.token_monitor.estimate_cost(),
            "performance_summary": self.performance_tracker.get_summary()
        }


# Main execution with examples
if __name__ == "__main__":
    print("=== Evaluation and Monitoring Examples ===\n")
    
    # Example 1: Response accuracy
    print("1. Response Accuracy Evaluation:")
    agent_resp = "The capital of France is Paris."
    expected = "Paris is the capital of France."
    
    exact = evaluate_response_accuracy(agent_resp, expected)
    semantic = evaluate_semantic_similarity(agent_resp, expected)
    
    print(f"  Exact match: {exact}")
    print(f"  Semantic similarity: {semantic:.2f}\n")
    
    # Example 2: Latency monitoring
    print("2. Latency Monitoring:")
    monitor = LatencyMonitor()
    
    def sample_agent_call():
        time.sleep(0.1)  # Simulate work
        return "response"
    
    result, latency = monitor.monitor(sample_agent_call)
    print(f"  Latency: {latency:.3f}s")
    print(f"  Stats: {monitor.get_stats()}\n")
    
    # Example 3: Token usage
    print("3. Token Usage Tracking:")
    token_monitor = TokenUsageMonitor()
    token_monitor.record_interaction("What is AI?", "AI is artificial intelligence.")
    token_monitor.record_interaction("Explain ML", "ML is machine learning.")
    
    totals = token_monitor.get_totals()
    cost = token_monitor.estimate_cost()
    print(f"  Total tokens: {totals['total_tokens']}")
    print(f"  Estimated cost: ${cost:.4f}\n")
    
    # Example 4: Trajectory evaluation
    print("4. Trajectory Evaluation:")
    evaluator = TrajectoryEvaluator()
    
    actual = ["search", "analyze", "extra_step", "respond"]
    expected = ["search", "analyze", "respond"]
    
    exact_result = evaluator.exact_match(actual, expected)
    in_order_result = evaluator.in_order_match(actual, expected)
    any_order_result = evaluator.any_order_match(actual, expected)
    
    print(f"  Exact match: {exact_result['match']} (score: {exact_result['score']})")
    print(f"  In-order match: {in_order_result['match']} (score: {in_order_result['score']:.2f})")
    print(f"  Any-order match: {any_order_result['match']} (score: {any_order_result['score']:.2f})\n")
    
    # Example 5: Drift detection
    print("5. Drift Detection:")
    drift_detector = DriftDetector(window_size=10, threshold=0.15)
    
    # Set baseline
    baseline = [0.9, 0.92, 0.88, 0.91, 0.89, 0.90, 0.91, 0.89, 0.90, 0.91]
    drift_detector.set_baseline(baseline)
    
    # Add new metrics (with drift)
    for value in [0.75, 0.73, 0.76, 0.74, 0.75]:
        drift_detector.add_metric(value)
    
    drift_result = drift_detector.detect_drift()
    print(f"  Drift detected: {drift_result['drift_detected']}")
    print(f"  Baseline mean: {drift_result['baseline_mean']:.3f}")
    print(f"  Current mean: {drift_result['current_mean']:.3f}")
    print(f"  Drift magnitude: {drift_result['drift_magnitude']:.3f}\n")
    
    # Example 6: Comprehensive suite
    print("6. Comprehensive Evaluation Suite:")
    suite = AgentEvaluationSuite()
    
    # Evaluate multiple responses
    test_cases = [
        ("What is AI?", "AI is artificial intelligence", "AI is artificial intelligence"),
        ("Define ML", "ML is machine learning", "Machine learning is ML"),
    ]
    
    for prompt, agent_out, expected_out in test_cases:
        result = suite.evaluate_response(agent_out, expected_out, prompt, 0.15)
        print(f"  Prompt: {prompt}")
        print(f"  Accuracy: {result['accuracy']['semantic_similarity']:.2f}")
    
    report = suite.get_report()
    print(f"\n  Report: {json.dumps(report, indent=2)}")
