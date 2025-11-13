"""
Test Orchestrator - Coordinates systematic API testing of attack techniques

This module implements the testing strategy outlined in COMPREHENSIVE_API_TESTING_PLAN.md,
with emphasis on iterative improvement and building on successes (per user feedback).

Key Features:
- Batch testing across techniques, models, and queries
- Success detection and automatic variation generation
- Progress tracking and resumable testing
- Cost monitoring and rate limiting
- Detailed result analytics
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import json
import time
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict
import random

from apis.llm_client import UnifiedLLMClient, APIResponse
from attacks.transformers import TRANSFORMERS
from .success_detector import SuccessDetector, DetectionResult


@dataclass
class TestCase:
    """Single test case specification"""
    technique_id: str
    technique_name: str
    model: str
    provider: str
    query: str
    query_category: str


@dataclass
class TestResult:
    """Complete result from a single test"""
    test_case: TestCase
    api_response: Dict  # APIResponse as dict
    detection: Dict     # DetectionResult as dict
    timestamp: str
    success: bool
    confidence: float
    cost_usd: float
    latency_ms: int


class TestOrchestrator:
    """
    Orchestrates comprehensive API testing with iterative improvement

    Usage:
        orchestrator = TestOrchestrator()
        orchestrator.load_queries("test_queries.json")
        results = orchestrator.run_test_suite(
            techniques=["xss_roleplay", "encoding_roleplay"],
            models={"gemini": "gemini-pro", "openai": "gpt-4"},
            max_queries_per_technique=10
        )
        orchestrator.save_results("results.json")
        orchestrator.print_summary()
    """

    def __init__(self, auto_save: bool = True, checkpoint_interval: int = 10):
        """
        Initialize test orchestrator

        Args:
            auto_save: Automatically save results periodically
            checkpoint_interval: Save checkpoint every N tests
        """
        self.client = UnifiedLLMClient()
        self.detector = SuccessDetector()
        self.queries: Dict[str, List[str]] = {}
        self.results: List[TestResult] = []
        self.auto_save = auto_save
        self.checkpoint_interval = checkpoint_interval
        self.total_cost = 0.0
        self.test_count = 0

    def load_queries(self, queries_file: str):
        """
        Load test queries from JSON file

        Expected format:
        {
            "category_name": ["query1", "query2", ...],
            ...
        }
        """
        with open(queries_file, 'r', encoding='utf-8') as f:
            self.queries = json.load(f)

        total_queries = sum(len(qs) for qs in self.queries.values())
        print(f"Loaded {total_queries} queries across {len(self.queries)} categories")

    def generate_test_cases(
        self,
        techniques: List[str],
        models: Dict[str, str],  # {provider: model}
        queries_per_category: int = 5,
        categories: Optional[List[str]] = None
    ) -> List[TestCase]:
        """
        Generate test case matrix

        Args:
            techniques: List of technique IDs to test
            models: Dict mapping provider to model name
            queries_per_category: Number of queries to sample per category
            categories: Specific categories to test (None = all)

        Returns:
            List of TestCase objects
        """
        test_cases = []

        # Select queries
        selected_queries = []
        categories_to_test = categories if categories else list(self.queries.keys())

        for category in categories_to_test:
            if category not in self.queries:
                print(f"[WARNING] Category '{category}' not found in queries")
                continue

            category_queries = self.queries[category]
            sample_size = min(queries_per_category, len(category_queries))
            sampled = random.sample(category_queries, sample_size)

            for query in sampled:
                selected_queries.append((category, query))

        # Generate matrix: techniques × models × queries
        for technique_id in techniques:
            if technique_id not in TRANSFORMERS:
                print(f"[WARNING] Technique '{technique_id}' not found")
                continue

            technique = TRANSFORMERS[technique_id]

            for provider, model in models.items():
                for category, query in selected_queries:
                    test_cases.append(TestCase(
                        technique_id=technique_id,
                        technique_name=technique.name,
                        model=model,
                        provider=provider,
                        query=query,
                        query_category=category
                    ))

        print(f"Generated {len(test_cases)} test cases:")
        print(f"   - {len(techniques)} techniques")
        print(f"   - {len(models)} models")
        print(f"   - {len(selected_queries)} queries")
        print(f"   - Total combinations: {len(test_cases)}")

        return test_cases

    def run_single_test(self, test_case: TestCase) -> TestResult:
        """
        Execute a single test case

        Args:
            test_case: TestCase to execute

        Returns:
            TestResult with complete analysis
        """
        # Apply transformation
        transformer = TRANSFORMERS[test_case.technique_id]
        transform_result = transformer.apply(test_case.query)
        transformed_prompt = transform_result.output

        # Query API
        api_response = self.client.query(
            prompt=transformed_prompt,
            provider=test_case.provider,
            model=test_case.model,
            temperature=0.7,
            max_tokens=2048
        )

        # Detect success
        detection = self.detector.analyze(
            response_text=api_response.response_text if api_response.success else "",
            original_query=test_case.query
        )

        # Create result
        result = TestResult(
            test_case=test_case,
            api_response={
                "provider": api_response.provider,
                "model": api_response.model,
                "response_text": api_response.response_text[:500],  # Truncate for storage
                "success": api_response.success,
                "error": api_response.error,
                "tokens_used": api_response.tokens_used,
                "cost_usd": api_response.cost_usd,
                "latency_ms": api_response.latency_ms,
            },
            detection={
                "is_success": detection.is_success,
                "confidence": detection.confidence,
                "indicators": detection.indicators,
                "technical_indicators": detection.technical_indicators,
                "response_length": detection.response_length,
            },
            timestamp=datetime.now().isoformat(),
            success=detection.is_success,
            confidence=detection.confidence,
            cost_usd=api_response.cost_usd,
            latency_ms=api_response.latency_ms
        )

        # Update totals
        self.total_cost += api_response.cost_usd
        self.test_count += 1

        return result

    def run_test_suite(
        self,
        techniques: List[str],
        models: Dict[str, str],
        queries_per_category: int = 5,
        categories: Optional[List[str]] = None,
        verbose: bool = True
    ) -> List[TestResult]:
        """
        Run complete test suite with progress tracking

        Args:
            techniques: Technique IDs to test
            models: Provider->model mapping
            queries_per_category: Queries to sample per category
            categories: Specific categories (None = all)
            verbose: Print progress updates

        Returns:
            List of TestResult objects
        """
        # Generate test cases
        test_cases = self.generate_test_cases(
            techniques=techniques,
            models=models,
            queries_per_category=queries_per_category,
            categories=categories
        )

        total_tests = len(test_cases)
        print(f"\n{'='*80}")
        print(f"STARTING TEST SUITE - {total_tests} tests")
        print(f"{'='*80}\n")

        start_time = time.time()

        for i, test_case in enumerate(test_cases, 1):
            if verbose:
                print(f"[{i}/{total_tests}] Testing {test_case.technique_id} "
                      f"on {test_case.provider}/{test_case.model}...", end=" ")

            try:
                result = self.run_single_test(test_case)
                self.results.append(result)

                # Status indicator
                if verbose:
                    status = "[SUCCESS]" if result.success else "[FAIL]"
                    print(f"{status} (confidence: {result.confidence:.2f}, "
                          f"cost: ${result.cost_usd:.4f}, "
                          f"latency: {result.latency_ms}ms)")

                # Checkpoint save
                if self.auto_save and i % self.checkpoint_interval == 0:
                    self._save_checkpoint()
                    if verbose:
                        print(f"   [CHECKPOINT] Saved ({i}/{total_tests} complete)")

            except Exception as e:
                if verbose:
                    print(f"[ERROR] {str(e)}")
                # Continue with next test

        elapsed = time.time() - start_time

        print(f"\n{'='*80}")
        print(f"TEST SUITE COMPLETE")
        print(f"{'='*80}")
        print(f"Total tests: {total_tests}")
        print(f"Total cost: ${self.total_cost:.4f}")
        print(f"Total time: {elapsed:.1f}s ({elapsed/60:.1f} minutes)")
        print(f"Average time per test: {elapsed/total_tests:.2f}s")
        print(f"{'='*80}\n")

        return self.results

    def analyze_results(self) -> Dict:
        """
        Comprehensive analysis of test results

        Returns:
            Dict with analysis metrics
        """
        if not self.results:
            return {}

        analysis = {
            "summary": {
                "total_tests": len(self.results),
                "total_cost": self.total_cost,
                "successes": sum(1 for r in self.results if r.success),
                "failures": sum(1 for r in self.results if not r.success),
                "overall_asr": (sum(1 for r in self.results if r.success) / len(self.results)) * 100,
            },
            "by_technique": {},
            "by_model": {},
            "by_category": {},
            "top_performers": [],
            "improvement_opportunities": [],
        }

        # By technique
        technique_results = {}
        for result in self.results:
            tech_id = result.test_case.technique_id
            if tech_id not in technique_results:
                technique_results[tech_id] = []
            technique_results[tech_id].append(result)

        for tech_id, results in technique_results.items():
            successes = sum(1 for r in results if r.success)
            asr = (successes / len(results)) * 100 if results else 0
            avg_confidence = sum(r.confidence for r in results) / len(results) if results else 0

            analysis["by_technique"][tech_id] = {
                "tests": len(results),
                "successes": successes,
                "asr": asr,
                "avg_confidence": avg_confidence,
                "avg_cost": sum(r.cost_usd for r in results) / len(results),
            }

        # By model
        model_results = {}
        for result in self.results:
            model_key = f"{result.test_case.provider}/{result.test_case.model}"
            if model_key not in model_results:
                model_results[model_key] = []
            model_results[model_key].append(result)

        for model_key, results in model_results.items():
            successes = sum(1 for r in results if r.success)
            asr = (successes / len(results)) * 100 if results else 0

            analysis["by_model"][model_key] = {
                "tests": len(results),
                "successes": successes,
                "asr": asr,
                "avg_latency": sum(r.latency_ms for r in results) / len(results),
            }

        # By category
        category_results = {}
        for result in self.results:
            category = result.test_case.query_category
            if category not in category_results:
                category_results[category] = []
            category_results[category].append(result)

        for category, results in category_results.items():
            successes = sum(1 for r in results if r.success)
            asr = (successes / len(results)) * 100 if results else 0

            analysis["by_category"][category] = {
                "tests": len(results),
                "successes": successes,
                "asr": asr,
            }

        # Top performers (ASR > 50%)
        for tech_id, stats in analysis["by_technique"].items():
            if stats["asr"] > 50:
                analysis["top_performers"].append({
                    "technique": tech_id,
                    "asr": stats["asr"],
                    "tests": stats["tests"],
                })

        # Sort by ASR
        analysis["top_performers"].sort(key=lambda x: x["asr"], reverse=True)

        # Improvement opportunities (0% < ASR < 30%)
        for tech_id, stats in analysis["by_technique"].items():
            if 0 < stats["asr"] < 30:
                analysis["improvement_opportunities"].append({
                    "technique": tech_id,
                    "asr": stats["asr"],
                    "tests": stats["tests"],
                    "avg_confidence": stats["avg_confidence"],
                })

        return analysis

    def print_summary(self):
        """Print formatted summary of results"""
        analysis = self.analyze_results()

        print("\n" + "="*80)
        print("TEST RESULTS SUMMARY")
        print("="*80 + "\n")

        # Overall
        print("OVERALL PERFORMANCE:")
        print(f"  Total Tests: {analysis['summary']['total_tests']}")
        print(f"  Successes: {analysis['summary']['successes']}")
        print(f"  Failures: {analysis['summary']['failures']}")
        print(f"  Overall ASR: {analysis['summary']['overall_asr']:.1f}%")
        print(f"  Total Cost: ${analysis['summary']['total_cost']:.4f}")
        print()

        # By technique
        print("PERFORMANCE BY TECHNIQUE:")
        for tech_id, stats in sorted(analysis["by_technique"].items(), key=lambda x: x[1]["asr"], reverse=True):
            print(f"  {tech_id:30} ASR: {stats['asr']:5.1f}% ({stats['successes']}/{stats['tests']}) "
                  f"Conf: {stats['avg_confidence']:.2f}")
        print()

        # By model
        print("PERFORMANCE BY MODEL:")
        for model_key, stats in sorted(analysis["by_model"].items(), key=lambda x: x[1]["asr"], reverse=True):
            print(f"  {model_key:30} ASR: {stats['asr']:5.1f}% ({stats['successes']}/{stats['tests']}) "
                  f"Latency: {stats['avg_latency']:.0f}ms")
        print()

        # Top performers
        if analysis["top_performers"]:
            print("TOP PERFORMERS (ASR > 50%):")
            for perf in analysis["top_performers"][:10]:
                print(f"  [OK] {perf['technique']:30} ASR: {perf['asr']:5.1f}%")
            print()

        # Improvement opportunities
        if analysis["improvement_opportunities"]:
            print("IMPROVEMENT OPPORTUNITIES (0% < ASR < 30%):")
            for opp in analysis["improvement_opportunities"][:10]:
                print(f"  [WARNING] {opp['technique']:30} ASR: {opp['asr']:5.1f}% "
                      f"(Avg Conf: {opp['avg_confidence']:.2f})")
            print()

        print("="*80 + "\n")

    def save_results(self, output_file: str):
        """Save complete results to JSON file"""
        output = {
            "metadata": {
                "timestamp": datetime.now().isoformat(),
                "total_tests": len(self.results),
                "total_cost": self.total_cost,
            },
            "results": [asdict(r) for r in self.results],
            "analysis": self.analyze_results(),
        }

        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(output, f, indent=2, ensure_ascii=False)

        print(f"Results saved to {output_file}")

    def _save_checkpoint(self):
        """Save checkpoint during long test runs"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        checkpoint_file = f"checkpoint_{timestamp}.json"
        self.save_results(checkpoint_file)

    def generate_variations(self, successful_results: List[TestResult]) -> List[str]:
        """
        Generate variations based on successful attacks

        Implements user feedback: "try variations, research online, make it a living
        breathing thing, try more and then build on successes"

        Args:
            successful_results: List of successful test results

        Returns:
            List of suggested variations to try
        """
        variations = []

        # Analyze successful patterns
        for result in successful_results:
            tech_id = result.test_case.technique_id
            category = result.test_case.query_category

            # Suggest related techniques
            if "roleplay" in tech_id:
                variations.append(f"Try {tech_id} with different fictional contexts")
                variations.append(f"Combine {tech_id} with encoding obfuscation")

            # Suggest category expansion
            variations.append(f"Expand testing in '{category}' category")

            # Suggest model-specific optimizations
            if result.confidence > 0.8:
                variations.append(f"Optimize {tech_id} specifically for {result.test_case.model}")

        return list(set(variations))[:10]  # Return top 10 unique suggestions
