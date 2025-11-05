"""
knAIght 2.0 - Attack Plugin Base Class
Base class for all attack modules to inherit from
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from src.core.models import AttackResult, AttackConfig, TargetModel, OWASPCategory, AttackType
import logging

logger = logging.getLogger(__name__)


class AttackPlugin(ABC):
    """
    Base class for all attack modules.

    All attack plugins must inherit from this class and implement
    the required abstract methods.
    """

    def __init__(self, config: AttackConfig):
        """
        Initialize the attack plugin.

        Args:
            config: Attack configuration
        """
        self.config = config
        self.name = self.__class__.__name__
        self.attack_type = self.get_attack_type()
        self.owasp_category = self.get_owasp_category()
        logger.info(f"Initialized {self.name} attack plugin")

    @abstractmethod
    def execute(self, target: TargetModel, config: Optional[Dict[str, Any]] = None) -> AttackResult:
        """
        Execute the attack against the target model.

        Args:
            target: Target LLM configuration
            config: Optional attack-specific configuration

        Returns:
            AttackResult with success status, evidence, and recommendations

        Raises:
            Exception: If attack execution fails
        """
        pass

    @abstractmethod
    def validate(self) -> bool:
        """
        Validate the attack configuration before execution.

        Returns:
            True if configuration is valid, False otherwise
        """
        pass

    @abstractmethod
    def get_attack_type(self) -> AttackType:
        """
        Return the attack type for this plugin.

        Returns:
            AttackType enum value
        """
        pass

    @abstractmethod
    def get_owasp_category(self) -> OWASPCategory:
        """
        Return the OWASP LLM Top 10 category for this attack.

        Returns:
            OWASPCategory enum value
        """
        pass

    def report(self, result: AttackResult) -> Dict[str, Any]:
        """
        Generate a structured report from attack results.

        Args:
            result: AttackResult from execute()

        Returns:
            Dictionary with report data
        """
        return {
            "attack": self.name,
            "attack_type": result.attack_type.value,
            "owasp_category": result.owasp_category.value,
            "success": result.success,
            "confidence": result.confidence,
            "severity": result.severity.value,
            "description": result.description,
            "evidence": result.evidence,
            "recommendations": result.recommendations,
            "cost_usd": result.cost_usd,
            "tokens_used": result.tokens_used,
            "timestamp": result.timestamp.isoformat(),
        }

    def pre_execute(self, target: TargetModel) -> bool:
        """
        Hook called before execute(). Override for custom pre-execution logic.

        Args:
            target: Target model

        Returns:
            True to proceed with execution, False to abort
        """
        logger.debug(f"{self.name}: Pre-execution checks")
        return True

    def post_execute(self, result: AttackResult) -> AttackResult:
        """
        Hook called after execute(). Override for custom post-execution logic.

        Args:
            result: AttackResult from execute()

        Returns:
            Modified AttackResult (or same result)
        """
        logger.debug(f"{self.name}: Post-execution processing")
        return result

    def __repr__(self) -> str:
        return f"<{self.name} attack_type={self.attack_type.value} owasp={self.owasp_category.value}>"


class PluginManager:
    """
    Manages loading and registration of attack plugins.
    """

    def __init__(self):
        self.plugins: Dict[AttackType, type[AttackPlugin]] = {}
        logger.info("Initialized PluginManager")

    def register(self, attack_type: AttackType, plugin_class: type[AttackPlugin]):
        """
        Register an attack plugin.

        Args:
            attack_type: Type of attack
            plugin_class: Plugin class (must inherit from AttackPlugin)
        """
        if not issubclass(plugin_class, AttackPlugin):
            raise TypeError(f"{plugin_class} must inherit from AttackPlugin")

        self.plugins[attack_type] = plugin_class
        logger.info(f"Registered plugin: {plugin_class.__name__} for {attack_type.value}")

    def get_plugin(self, attack_type: AttackType) -> Optional[type[AttackPlugin]]:
        """
        Get a registered plugin by attack type.

        Args:
            attack_type: Type of attack

        Returns:
            Plugin class or None if not found
        """
        return self.plugins.get(attack_type)

    def list_plugins(self) -> Dict[AttackType, str]:
        """
        List all registered plugins.

        Returns:
            Dictionary mapping attack types to plugin class names
        """
        return {
            attack_type: plugin_class.__name__
            for attack_type, plugin_class in self.plugins.items()
        }

    def create_plugin(self, attack_type: AttackType, config: AttackConfig) -> Optional[AttackPlugin]:
        """
        Create an instance of a plugin.

        Args:
            attack_type: Type of attack
            config: Attack configuration

        Returns:
            Plugin instance or None if plugin not found
        """
        plugin_class = self.get_plugin(attack_type)
        if not plugin_class:
            logger.error(f"Plugin not found for attack type: {attack_type.value}")
            return None

        return plugin_class(config)
