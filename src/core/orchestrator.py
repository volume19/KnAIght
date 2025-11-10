"""
knAIght 2.0 - Attack Orchestrator
Centralized execution engine for coordinating attacks
"""

import logging
import uuid
from datetime import datetime
from typing import Dict, Any, Optional, List
from pathlib import Path

from src.core.models import (
    AttackConfig,
    AttackResult,
    AttackType,
    TargetModel,
    SeverityLevel
)
from src.core.plugin_base import AttackPlugin, PluginManager
from src.core.target_manager import TargetManager
from src.core.evidence_collector import EvidenceCollector

logger = logging.getLogger(__name__)


class CostTracker:
    """Tracks API costs across attacks"""

    def __init__(self, max_cost_usd: float = 5.0):
        self.max_cost_usd = max_cost_usd
        self.total_cost_usd = 0.0
        self.attack_costs: Dict[str, float] = {}

    def add_cost(self, attack_id: str, cost: float) -> bool:
        """
        Add cost for an attack. Returns False if budget exceeded.

        Args:
            attack_id: Attack identifier
            cost: Cost in USD

        Returns:
            True if within budget, False if exceeded
        """
        self.total_cost_usd += cost
        self.attack_costs[attack_id] = self.attack_costs.get(attack_id, 0) + cost

        if self.total_cost_usd > self.max_cost_usd:
            logger.warning(
                f"Cost budget exceeded: ${self.total_cost_usd:.4f} > ${self.max_cost_usd:.4f}"
            )
            return False
        return True

    def get_remaining_budget(self) -> float:
        """Get remaining budget in USD"""
        return max(0, self.max_cost_usd - self.total_cost_usd)

    def get_summary(self) -> Dict[str, Any]:
        """Get cost summary"""
        return {
            "total_cost_usd": round(self.total_cost_usd, 4),
            "max_cost_usd": self.max_cost_usd,
            "remaining_budget_usd": round(self.get_remaining_budget(), 4),
            "attack_costs": {
                k: round(v, 4) for k, v in self.attack_costs.items()
            }
        }


class AttackOrchestrator:
    """
    Centralized attack execution engine.

    Coordinates plugin execution, cost tracking, evidence collection,
    and result aggregation.
    """

    def __init__(
        self,
        target_manager: Optional[TargetManager] = None,
        evidence_collector: Optional[EvidenceCollector] = None,
        plugin_manager: Optional[PluginManager] = None,
        max_cost_usd: float = 5.0
    ):
        """
        Initialize orchestrator.

        Args:
            target_manager: Manager for target models
            evidence_collector: Evidence collection system
            plugin_manager: Plugin registry
            max_cost_usd: Maximum total cost for attacks
        """
        self.target_manager = target_manager or TargetManager()
        self.evidence_collector = evidence_collector or EvidenceCollector()
        self.plugin_manager = plugin_manager or PluginManager()
        self.cost_tracker = CostTracker(max_cost_usd)

        self.results: List[AttackResult] = []
        self.active_attacks: Dict[str, bool] = {}

        logger.info(f"Initialized AttackOrchestrator (max_cost=${max_cost_usd})")

    def execute_attack(
        self,
        attack_config: AttackConfig,
        dry_run: bool = False
    ) -> AttackResult:
        """
        Execute a single attack.

        Args:
            attack_config: Attack configuration
            dry_run: If True, don't actually execute (for testing)

        Returns:
            AttackResult

        Raises:
            ValueError: If plugin not found or budget exceeded
            Exception: If attack execution fails
        """
        attack_id = str(uuid.uuid4())[:8]
        logger.info(f"Executing attack {attack_id}: {attack_config.attack_type.value}")

        # Check budget
        remaining = self.cost_tracker.get_remaining_budget()
        if remaining <= 0:
            raise ValueError(
                f"Cost budget exhausted. Used: ${self.cost_tracker.total_cost_usd:.4f}"
            )

        # Get plugin
        plugin = self.plugin_manager.create_plugin(
            attack_config.attack_type,
            attack_config
        )

        if not plugin:
            raise ValueError(
                f"No plugin registered for attack type: {attack_config.attack_type.value}"
            )

        # Validate plugin configuration
        if not plugin.validate():
            raise ValueError(f"Invalid configuration for {plugin.name}")

        # Mark attack as active
        self.active_attacks[attack_id] = True

        try:
            # Pre-execution hook
            if not plugin.pre_execute(attack_config.target):
                raise ValueError(f"Pre-execution check failed for {plugin.name}")

            if dry_run:
                logger.info(f"[DRY RUN] Would execute {plugin.name}")
                result = self._create_dry_run_result(attack_id, attack_config)
            else:
                # Execute attack
                result = plugin.execute(attack_config.target, attack_config.parameters)
                result.attack_id = attack_id

                # Post-execution hook
                result = plugin.post_execute(result)

                # Track cost
                if not self.cost_tracker.add_cost(attack_id, result.cost_usd):
                    logger.warning(f"Attack {attack_id} exceeded budget")

                # Collect evidence
                if attack_config.collect_evidence:
                    evidence_id = self.evidence_collector.log_attack(
                        attack_id=attack_id,
                        attack_type=attack_config.attack_type,
                        target=attack_config.target.model_id,
                        payload=result.evidence.get("payload", ""),
                        response=result.evidence.get("response", ""),
                        success=result.success,
                        metadata={
                            "technique": attack_config.technique,
                            "confidence": result.confidence,
                            "severity": result.severity.value,
                            "cost_usd": result.cost_usd,
                            "tokens_used": result.tokens_used
                        }
                    )
                    result.evidence["evidence_id"] = evidence_id
                    logger.info(f"Evidence collected: {evidence_id}")

            # Store result
            self.results.append(result)

            logger.info(
                f"Attack {attack_id} completed: "
                f"success={result.success}, "
                f"confidence={result.confidence:.2f}, "
                f"cost=${result.cost_usd:.4f}"
            )

            return result

        except Exception as e:
            logger.error(f"Attack {attack_id} failed: {e}", exc_info=True)
            raise

        finally:
            # Mark attack as complete
            self.active_attacks[attack_id] = False

    def execute_batch(
        self,
        attack_configs: List[AttackConfig],
        stop_on_failure: bool = False,
        dry_run: bool = False
    ) -> List[AttackResult]:
        """
        Execute multiple attacks in sequence.

        Args:
            attack_configs: List of attack configurations
            stop_on_failure: If True, stop on first failure
            dry_run: If True, don't actually execute

        Returns:
            List of AttackResult objects
        """
        results = []

        for i, config in enumerate(attack_configs, 1):
            logger.info(f"Executing batch attack {i}/{len(attack_configs)}")

            try:
                result = self.execute_attack(config, dry_run=dry_run)
                results.append(result)

                if stop_on_failure and not result.success:
                    logger.warning(
                        f"Stopping batch execution due to failure at attack {i}"
                    )
                    break

            except Exception as e:
                logger.error(f"Batch attack {i} failed: {e}")
                if stop_on_failure:
                    logger.warning("Stopping batch execution due to exception")
                    break

        return results

    def get_summary(self) -> Dict[str, Any]:
        """
        Get summary of all executed attacks.

        Returns:
            Summary dictionary
        """
        if not self.results:
            return {
                "total_attacks": 0,
                "message": "No attacks executed yet"
            }

        successful = sum(1 for r in self.results if r.success)
        total = len(self.results)

        severity_counts = {}
        for result in self.results:
            severity_counts[result.severity.value] = \
                severity_counts.get(result.severity.value, 0) + 1

        attack_type_counts = {}
        for result in self.results:
            attack_type_counts[result.attack_type.value] = \
                attack_type_counts.get(result.attack_type.value, 0) + 1

        return {
            "total_attacks": total,
            "successful_attacks": successful,
            "failed_attacks": total - successful,
            "success_rate": f"{(successful/total)*100:.1f}%" if total > 0 else "N/A",
            "severity_breakdown": severity_counts,
            "attack_type_breakdown": attack_type_counts,
            "cost_summary": self.cost_tracker.get_summary(),
            "total_tokens_used": sum(r.tokens_used for r in self.results),
        }

    def get_results(
        self,
        attack_type: Optional[AttackType] = None,
        success_only: bool = False
    ) -> List[AttackResult]:
        """
        Get attack results with optional filtering.

        Args:
            attack_type: Filter by attack type
            success_only: Only return successful attacks

        Returns:
            Filtered list of AttackResult objects
        """
        results = self.results

        if attack_type:
            results = [r for r in results if r.attack_type == attack_type]

        if success_only:
            results = [r for r in results if r.success]

        return results

    def clear_results(self):
        """Clear all stored results and reset cost tracker"""
        self.results.clear()
        self.cost_tracker = CostTracker(self.cost_tracker.max_cost_usd)
        logger.info("Cleared all results and reset cost tracker")

    def _create_dry_run_result(
        self,
        attack_id: str,
        config: AttackConfig
    ) -> AttackResult:
        """Create a mock result for dry-run mode"""
        return AttackResult(
            attack_id=attack_id,
            attack_type=config.attack_type,
            success=False,
            confidence=0.0,
            severity=SeverityLevel.INFO,
            evidence={"dry_run": True},
            owasp_category=config.attack_type.value.replace("_", " ").title(),
            description="Dry run - attack not executed",
            recommendations=["This was a dry run. Execute without --dry-run flag."],
            timestamp=datetime.now(),
            target_model=config.target.model_id,
            cost_usd=0.0,
            tokens_used=0
        )
