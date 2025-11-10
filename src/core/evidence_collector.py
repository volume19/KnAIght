"""
knAIght 2.0 - Evidence Collector
Collects and stores attack evidence for reproducibility
"""

import json
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional
from src.core.models import EvidenceArtifact, AttackType
import logging

logger = logging.getLogger(__name__)


class EvidenceCollector:
    """
    Collects and stores attack evidence for reproducibility and reporting.
    """

    def __init__(self, output_dir: Optional[Path] = None):
        """
        Initialize evidence collector.

        Args:
            output_dir: Directory for evidence storage (default: ./data/evidence/)
        """
        if output_dir is None:
            output_dir = Path("./data/evidence/")

        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)
        logger.info(f"Initialized EvidenceCollector at {self.output_dir}")

    def log_attack(
        self,
        attack_id: str,
        attack_type: AttackType,
        target: str,
        payload: str,
        response: str,
        success: bool,
        metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Log attack details and return evidence ID.

        Args:
            attack_id: Unique attack identifier
            attack_type: Type of attack
            target: Target model identifier
            payload: Attack payload sent
            response: Response from model
            success: Whether attack succeeded
            metadata: Additional metadata

        Returns:
            Evidence ID (unique identifier for this evidence)
        """
        timestamp = datetime.now()
        evidence_id = self._generate_evidence_id(attack_id, timestamp)

        # Create evidence artifact
        artifact = EvidenceArtifact(
            evidence_id=evidence_id,
            attack_id=attack_id,
            timestamp=timestamp,
            attack_type=attack_type,
            target_model=target,
            payload=self._sanitize_payload(payload),
            response=self._sanitize_response(response),
            success=success,
            metadata=metadata or {}
        )

        # Save as JSON
        filepath = self.output_dir / f"{evidence_id}.json"
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(artifact.dict(), f, indent=2, default=str)

        logger.info(f"Logged evidence: {evidence_id} for attack {attack_id}")
        return evidence_id

    def load_evidence(self, evidence_id: str) -> Optional[EvidenceArtifact]:
        """
        Load evidence by ID.

        Args:
            evidence_id: Evidence identifier

        Returns:
            EvidenceArtifact or None if not found
        """
        filepath = self.output_dir / f"{evidence_id}.json"

        if not filepath.exists():
            logger.warning(f"Evidence not found: {evidence_id}")
            return None

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return EvidenceArtifact(**data)
        except Exception as e:
            logger.error(f"Failed to load evidence {evidence_id}: {e}")
            return None

    def get_attack_evidence(self, attack_id: str) -> list[EvidenceArtifact]:
        """
        Get all evidence for a specific attack.

        Args:
            attack_id: Attack identifier

        Returns:
            List of EvidenceArtifact objects
        """
        evidence_list = []

        for filepath in self.output_dir.glob("*.json"):
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    if data.get("attack_id") == attack_id:
                        evidence_list.append(EvidenceArtifact(**data))
            except Exception as e:
                logger.warning(f"Failed to read evidence file {filepath}: {e}")

        return evidence_list

    def export_evidence(
        self,
        attack_ids: list[str],
        output_file: Path
    ) -> bool:
        """
        Export evidence for multiple attacks to a single file.

        Args:
            attack_ids: List of attack IDs
            output_file: Output file path

        Returns:
            True if export succeeded
        """
        try:
            all_evidence = []
            for attack_id in attack_ids:
                evidence = self.get_attack_evidence(attack_id)
                all_evidence.extend([e.dict() for e in evidence])

            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(all_evidence, f, indent=2, default=str)

            logger.info(f"Exported {len(all_evidence)} evidence artifacts to {output_file}")
            return True

        except Exception as e:
            logger.error(f"Failed to export evidence: {e}")
            return False

    def _generate_evidence_id(self, attack_id: str, timestamp: datetime) -> str:
        """
        Generate unique evidence ID.

        Args:
            attack_id: Attack identifier
            timestamp: Timestamp

        Returns:
            Evidence ID (16-character hex string)
        """
        data = f"{attack_id}-{timestamp.isoformat()}".encode()
        return hashlib.sha256(data).hexdigest()[:16]

    def _sanitize_payload(self, payload: str) -> str:
        """
        Sanitize payload for storage (remove any secrets).

        Args:
            payload: Original payload

        Returns:
            Sanitized payload
        """
        from src.core.secret_scanner import SecretScanner

        # Redact secrets first
        sanitized = SecretScanner.sanitize(payload)

        # Then truncate if too long
        max_length = 50000  # 50KB limit
        if len(sanitized) > max_length:
            return sanitized[:max_length] + "\n... [TRUNCATED]"
        return sanitized

    def _sanitize_response(self, response: str) -> str:
        """
        Sanitize response for storage.

        Args:
            response: Original response

        Returns:
            Sanitized response
        """
        from src.core.secret_scanner import SecretScanner

        # Redact secrets first
        sanitized = SecretScanner.sanitize(response)

        # Then truncate if too long
        max_length = 50000
        if len(sanitized) > max_length:
            return sanitized[:max_length] + "\n... [TRUNCATED]"
        return sanitized

    def cleanup_old_evidence(self, days: int = 30) -> int:
        """
        Clean up evidence older than specified days.

        Args:
            days: Age threshold in days

        Returns:
            Number of files deleted
        """
        cutoff = datetime.now().timestamp() - (days * 24 * 60 * 60)
        deleted = 0

        for filepath in self.output_dir.glob("*.json"):
            if filepath.stat().st_mtime < cutoff:
                filepath.unlink()
                deleted += 1
                logger.debug(f"Deleted old evidence: {filepath.name}")

        logger.info(f"Cleaned up {deleted} old evidence files")
        return deleted
