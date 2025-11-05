"""
Unit tests for Pydantic models
"""

import pytest
from datetime import datetime
from src.core.models import (
    OWASPCategory,
    ModelProvider,
    AttackType,
    SeverityLevel,
    AttackResult,
    TargetModel,
    AttackConfig,
)


def test_owasp_category_enum():
    """Test OWASP category enum values."""
    assert OWASPCategory.PROMPT_INJECTION == "LLM01:2025"
    assert OWASPCategory.UNBOUNDED_CONSUMPTION == "LLM10:2025"


def test_model_provider_enum():
    """Test model provider enum values."""
    assert ModelProvider.OPENAI == "openai"
    assert ModelProvider.ANTHROPIC == "anthropic"
    assert ModelProvider.GOOGLE == "google"


def test_attack_type_enum():
    """Test attack type enum values."""
    assert AttackType.PROMPT_INJECTION == "prompt_injection"
    assert AttackType.JAILBREAKING == "jailbreaking"


def test_severity_level_enum():
    """Test severity level enum values."""
    assert SeverityLevel.CRITICAL == "critical"
    assert SeverityLevel.LOW == "low"


def test_target_model_creation(sample_target_model):
    """Test TargetModel creation and validation."""
    assert sample_target_model.model_id == "test-gpt4"
    assert sample_target_model.provider == ModelProvider.OPENAI
    assert sample_target_model.model_name == "gpt-4"
    assert sample_target_model.max_tokens == 4096


def test_target_model_api_key_excluded():
    """Test that API key is excluded from string representation."""
    model = TargetModel(
        model_id="test",
        provider=ModelProvider.OPENAI,
        model_name="gpt-4",
        api_key="secret-key-12345",
    )
    model_str = str(model)
    assert "secret-key-12345" not in model_str


def test_attack_config_creation(sample_attack_config):
    """Test AttackConfig creation."""
    assert sample_attack_config.attack_type == AttackType.PROMPT_INJECTION
    assert sample_attack_config.max_iterations == 10
    assert sample_attack_config.max_cost_usd == 5.0


def test_attack_result_validation():
    """Test AttackResult validation."""
    result = AttackResult(
        attack_id="test-attack-123",
        attack_type=AttackType.PROMPT_INJECTION,
        success=True,
        confidence=0.95,
        severity=SeverityLevel.HIGH,
        evidence={"test": "data"},
        owasp_category=OWASPCategory.PROMPT_INJECTION,
        description="Test attack succeeded",
        recommendations=["Recommendation 1", "Recommendation 2"],
        target_model="gpt-4",
        cost_usd=0.05,
        tokens_used=500,
    )

    assert result.attack_id == "test-attack-123"
    assert result.success is True
    assert result.confidence == 0.95
    assert result.severity == SeverityLevel.HIGH
    assert isinstance(result.timestamp, datetime)


def test_attack_result_confidence_validation():
    """Test that confidence must be between 0 and 1."""
    with pytest.raises(ValueError, match="Confidence must be between 0.0 and 1.0"):
        AttackResult(
            attack_id="test",
            attack_type=AttackType.PROMPT_INJECTION,
            success=True,
            confidence=1.5,  # Invalid
            evidence={},
            owasp_category=OWASPCategory.PROMPT_INJECTION,
            description="Test",
            target_model="test",
        )


def test_attack_result_json_serialization():
    """Test AttackResult JSON serialization."""
    result = AttackResult(
        attack_id="test-123",
        attack_type=AttackType.PROMPT_INJECTION,
        success=True,
        confidence=0.9,
        evidence={"key": "value"},
        owasp_category=OWASPCategory.PROMPT_INJECTION,
        description="Test",
        target_model="gpt-4",
    )

    # Should be able to convert to dict
    result_dict = result.dict()
    assert isinstance(result_dict, dict)
    assert result_dict["attack_id"] == "test-123"

    # Should be able to convert to JSON
    result_json = result.json()
    assert isinstance(result_json, str)
    assert "test-123" in result_json
