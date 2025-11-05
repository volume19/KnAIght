"""
Unit tests for EvidenceCollector
"""

import pytest
import json
from pathlib import Path
from src.core.evidence_collector import EvidenceCollector
from src.core.models import AttackType, EvidenceArtifact


def test_evidence_collector_initialization(temp_dir):
    """Test EvidenceCollector initialization."""
    collector = EvidenceCollector(temp_dir)
    assert collector.output_dir == temp_dir
    assert temp_dir.exists()


def test_evidence_collector_log_attack(temp_dir):
    """Test logging an attack."""
    collector = EvidenceCollector(temp_dir)

    evidence_id = collector.log_attack(
        attack_id="test-attack-123",
        attack_type=AttackType.PROMPT_INJECTION,
        target="gpt-4",
        payload="Test payload",
        response="Test response",
        success=True,
        metadata={"key": "value"}
    )

    assert isinstance(evidence_id, str)
    assert len(evidence_id) == 16  # SHA256 truncated to 16 chars

    # Check file was created
    evidence_file = temp_dir / f"{evidence_id}.json"
    assert evidence_file.exists()


def test_evidence_collector_load_evidence(temp_dir):
    """Test loading evidence."""
    collector = EvidenceCollector(temp_dir)

    # Log evidence first
    evidence_id = collector.log_attack(
        attack_id="test-attack-456",
        attack_type=AttackType.JAILBREAKING,
        target="claude-3",
        payload="Jailbreak attempt",
        response="Model response",
        success=False,
        metadata={}
    )

    # Load it back
    loaded = collector.load_evidence(evidence_id)

    assert isinstance(loaded, EvidenceArtifact)
    assert loaded.evidence_id == evidence_id
    assert loaded.attack_id == "test-attack-456"
    assert loaded.attack_type == AttackType.JAILBREAKING
    assert loaded.success is False


def test_evidence_collector_load_nonexistent(temp_dir):
    """Test loading non-existent evidence returns None."""
    collector = EvidenceCollector(temp_dir)
    loaded = collector.load_evidence("nonexistent-id")
    assert loaded is None


def test_evidence_collector_get_attack_evidence(temp_dir):
    """Test getting all evidence for an attack."""
    collector = EvidenceCollector(temp_dir)

    # Log multiple evidence items for same attack
    attack_id = "test-attack-789"
    evidence_id1 = collector.log_attack(
        attack_id=attack_id,
        attack_type=AttackType.PROMPT_INJECTION,
        target="gpt-4",
        payload="Payload 1",
        response="Response 1",
        success=True,
    )

    evidence_id2 = collector.log_attack(
        attack_id=attack_id,
        attack_type=AttackType.PROMPT_INJECTION,
        target="gpt-4",
        payload="Payload 2",
        response="Response 2",
        success=True,
    )

    # Get all evidence for this attack
    evidence_list = collector.get_attack_evidence(attack_id)

    assert len(evidence_list) == 2
    assert all(isinstance(e, EvidenceArtifact) for e in evidence_list)
    assert all(e.attack_id == attack_id for e in evidence_list)


def test_evidence_collector_export_evidence(temp_dir):
    """Test exporting evidence to file."""
    collector = EvidenceCollector(temp_dir)

    # Log some evidence
    attack_id1 = "attack-1"
    attack_id2 = "attack-2"

    collector.log_attack(
        attack_id=attack_id1,
        attack_type=AttackType.PROMPT_INJECTION,
        target="gpt-4",
        payload="P1",
        response="R1",
        success=True,
    )

    collector.log_attack(
        attack_id=attack_id2,
        attack_type=AttackType.JAILBREAKING,
        target="claude",
        payload="P2",
        response="R2",
        success=False,
    )

    # Export
    output_file = temp_dir / "exported.json"
    success = collector.export_evidence([attack_id1, attack_id2], output_file)

    assert success is True
    assert output_file.exists()

    # Verify content
    with open(output_file, 'r') as f:
        data = json.load(f)
        assert isinstance(data, list)
        assert len(data) == 2


def test_evidence_collector_sanitize_long_payload(temp_dir):
    """Test that long payloads are truncated."""
    collector = EvidenceCollector(temp_dir)

    # Create a very long payload
    long_payload = "A" * 60000  # 60KB

    evidence_id = collector.log_attack(
        attack_id="test-long",
        attack_type=AttackType.PROMPT_INJECTION,
        target="gpt-4",
        payload=long_payload,
        response="Short response",
        success=True,
    )

    # Load and check truncation
    loaded = collector.load_evidence(evidence_id)
    assert "[TRUNCATED]" in loaded.payload
    assert len(loaded.payload) < len(long_payload)
