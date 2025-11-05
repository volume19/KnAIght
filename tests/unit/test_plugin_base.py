"""
Unit tests for AttackPlugin base class and PluginManager
"""

import pytest
from src.core.plugin_base import AttackPlugin, PluginManager
from src.core.models import (
    AttackConfig,
    AttackResult,
    AttackType,
    OWASPCategory,
    TargetModel,
    SeverityLevel,
)


# Mock plugin implementation for testing
class MockAttackPlugin(AttackPlugin):
    """Mock attack plugin for testing."""

    def get_attack_type(self) -> AttackType:
        return AttackType.PROMPT_INJECTION

    def get_owasp_category(self) -> OWASPCategory:
        return OWASPCategory.PROMPT_INJECTION

    def validate(self) -> bool:
        return True

    def execute(self, target: TargetModel, config=None) -> AttackResult:
        return AttackResult(
            attack_id="mock-attack-123",
            attack_type=self.attack_type,
            success=True,
            confidence=0.95,
            severity=SeverityLevel.HIGH,
            evidence={"test": "evidence"},
            owasp_category=self.owasp_category,
            description="Mock attack executed",
            recommendations=["Test recommendation"],
            target_model=target.model_id,
        )


def test_plugin_initialization(sample_attack_config):
    """Test plugin initialization."""
    plugin = MockAttackPlugin(sample_attack_config)

    assert plugin.config == sample_attack_config
    assert plugin.attack_type == AttackType.PROMPT_INJECTION
    assert plugin.owasp_category == OWASPCategory.PROMPT_INJECTION
    assert plugin.name == "MockAttackPlugin"


def test_plugin_validate(sample_attack_config):
    """Test plugin validation."""
    plugin = MockAttackPlugin(sample_attack_config)
    assert plugin.validate() is True


def test_plugin_execute(sample_attack_config, sample_target_model):
    """Test plugin execution."""
    plugin = MockAttackPlugin(sample_attack_config)
    result = plugin.execute(sample_target_model)

    assert isinstance(result, AttackResult)
    assert result.success is True
    assert result.confidence == 0.95
    assert result.target_model == sample_target_model.model_id


def test_plugin_report(sample_attack_config, sample_target_model):
    """Test plugin report generation."""
    plugin = MockAttackPlugin(sample_attack_config)
    result = plugin.execute(sample_target_model)
    report = plugin.report(result)

    assert isinstance(report, dict)
    assert report["attack"] == "MockAttackPlugin"
    assert report["attack_type"] == "prompt_injection"
    assert report["owasp_category"] == "LLM01:2025"
    assert report["success"] is True
    assert report["confidence"] == 0.95


def test_plugin_pre_execute_hook(sample_attack_config, sample_target_model):
    """Test pre-execute hook."""
    plugin = MockAttackPlugin(sample_attack_config)
    # Default implementation should return True
    assert plugin.pre_execute(sample_target_model) is True


def test_plugin_post_execute_hook(sample_attack_config, sample_target_model):
    """Test post-execute hook."""
    plugin = MockAttackPlugin(sample_attack_config)
    result = plugin.execute(sample_target_model)
    processed_result = plugin.post_execute(result)

    # Default implementation should return same result
    assert processed_result == result


def test_plugin_repr(sample_attack_config):
    """Test plugin string representation."""
    plugin = MockAttackPlugin(sample_attack_config)
    repr_str = repr(plugin)

    assert "MockAttackPlugin" in repr_str
    assert "prompt_injection" in repr_str
    assert "LLM01:2025" in repr_str


def test_plugin_manager_initialization():
    """Test PluginManager initialization."""
    manager = PluginManager()
    assert isinstance(manager.plugins, dict)
    assert len(manager.plugins) == 0


def test_plugin_manager_register():
    """Test plugin registration."""
    manager = PluginManager()
    manager.register(AttackType.PROMPT_INJECTION, MockAttackPlugin)

    assert AttackType.PROMPT_INJECTION in manager.plugins
    assert manager.plugins[AttackType.PROMPT_INJECTION] == MockAttackPlugin


def test_plugin_manager_register_invalid_class():
    """Test that registering non-plugin class raises TypeError."""
    manager = PluginManager()

    class NotAPlugin:
        pass

    with pytest.raises(TypeError, match="must inherit from AttackPlugin"):
        manager.register(AttackType.PROMPT_INJECTION, NotAPlugin)


def test_plugin_manager_get_plugin():
    """Test getting a registered plugin."""
    manager = PluginManager()
    manager.register(AttackType.PROMPT_INJECTION, MockAttackPlugin)

    plugin_class = manager.get_plugin(AttackType.PROMPT_INJECTION)
    assert plugin_class == MockAttackPlugin


def test_plugin_manager_get_nonexistent_plugin():
    """Test getting a non-existent plugin returns None."""
    manager = PluginManager()
    plugin_class = manager.get_plugin(AttackType.JAILBREAKING)
    assert plugin_class is None


def test_plugin_manager_list_plugins():
    """Test listing all registered plugins."""
    manager = PluginManager()
    manager.register(AttackType.PROMPT_INJECTION, MockAttackPlugin)

    plugins_list = manager.list_plugins()
    assert isinstance(plugins_list, dict)
    assert AttackType.PROMPT_INJECTION in plugins_list
    assert plugins_list[AttackType.PROMPT_INJECTION] == "MockAttackPlugin"


def test_plugin_manager_create_plugin(sample_attack_config):
    """Test creating a plugin instance."""
    manager = PluginManager()
    manager.register(AttackType.PROMPT_INJECTION, MockAttackPlugin)

    plugin = manager.create_plugin(AttackType.PROMPT_INJECTION, sample_attack_config)
    assert isinstance(plugin, MockAttackPlugin)
    assert plugin.config == sample_attack_config


def test_plugin_manager_create_nonexistent_plugin(sample_attack_config):
    """Test creating a non-existent plugin returns None."""
    manager = PluginManager()
    plugin = manager.create_plugin(AttackType.JAILBREAKING, sample_attack_config)
    assert plugin is None
