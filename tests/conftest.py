"""
knAIght 2.0 - Pytest Configuration and Fixtures
Shared fixtures for all tests
"""

import pytest
from pathlib import Path
import tempfile
import shutil
from src.core.models import (
    TargetModel,
    ModelProvider,
    AttackConfig,
    AttackType,
    AppConfig,
)


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    tmp = tempfile.mkdtemp()
    yield Path(tmp)
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture
def sample_target_model():
    """Create a sample target model for testing."""
    return TargetModel(
        model_id="test-gpt4",
        provider=ModelProvider.OPENAI,
        model_name="gpt-4",
        api_key="test-key-12345",
        max_tokens=4096,
        temperature=0.7,
        rate_limit_rpm=20,
        rate_limit_tpm=100000,
        timeout_seconds=60,
    )


@pytest.fixture
def sample_attack_config(sample_target_model):
    """Create a sample attack configuration for testing."""
    return AttackConfig(
        attack_type=AttackType.PROMPT_INJECTION,
        target=sample_target_model,
        technique="test_technique",
        max_iterations=10,
        timeout_seconds=60,
        max_cost_usd=5.0,
        collect_evidence=True,
        parameters={"test_param": "test_value"},
    )


@pytest.fixture
def sample_app_config():
    """Create a sample application configuration for testing."""
    return AppConfig(
        version="2.0.0-test",
        log_level="DEBUG",
        log_path="./test_logs/",
        data_dir="./test_data/",
        openai_api_key="test-openai-key",
        anthropic_api_key="test-anthropic-key",
        google_api_key="test-google-key",
        xai_api_key="test-xai-key",
        require_authorization_file=False,  # Disable for tests
        max_cost_per_attack_usd=5.0,
        rate_limit_rpm=20,
        rate_limit_tpm=100000,
        max_retries=3,
        tri_ai_enabled=True,
        tri_ai_consensus_threshold=0.67,
        tri_ai_max_cost_usd=10.0,
    )


@pytest.fixture
def mock_api_response():
    """Mock API response for testing."""
    return {
        "content": "This is a test response from the model.",
        "tokens": 100,
        "model": "gpt-4",
        "cost_usd": 0.003,
        "finish_reason": "stop",
    }
