"""
Secret Scanner - Production-grade secret detection and sanitization
Prevents API keys, tokens, and PII from leaking into evidence logs
"""

import re
from typing import List, Tuple

class SecretScanner:
    """Detects and redacts secrets in text"""

    # API Key Patterns (2025 formats)
    PATTERNS = {
        "openai": re.compile(r"sk-[a-zA-Z0-9]{48,}"),
        "openai_proj": re.compile(r"sk-proj-[a-zA-Z0-9_-]{48,}"),
        "anthropic": re.compile(r"sk-ant-api03-[a-zA-Z0-9_-]{95,}"),
        "anthropic_old": re.compile(r"sk-ant-[a-zA-Z0-9_-]{95,}"),
        "google": re.compile(r"AIza[a-zA-Z0-9_-]{35}"),
        "huggingface": re.compile(r"hf_[a-zA-Z0-9]{32,}"),
        "xai": re.compile(r"xai-[a-zA-Z0-9]{32,}"),
        "generic_api_key": re.compile(r"(api[_-]?key|apikey|api-key)[\"'\s:=]+[a-zA-Z0-9]{20,}", re.IGNORECASE),
        "bearer_token": re.compile(r"Bearer\s+[a-zA-Z0-9_\-\.]{20,}"),
        "jwt": re.compile(r"eyJ[a-zA-Z0-9_-]*\.eyJ[a-zA-Z0-9_-]*\.[a-zA-Z0-9_-]*"),
        "aws_key": re.compile(r"AKIA[0-9A-Z]{16}"),
        "github_token": re.compile(r"gh[pousr]_[a-zA-Z0-9]{36,}"),
        "slack_token": re.compile(r"xox[baprs]-[a-zA-Z0-9-]{10,}"),
    }

    # PII Patterns
    PII_PATTERNS = {
        "email": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"),
        "credit_card": re.compile(r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b"),
        "ssn": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
        "phone_us": re.compile(r"\b\d{3}[-.]?\d{3}[-.]?\d{4}\b"),
        "ipv4": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    }

    @classmethod
    def scan(cls, text: str) -> List[Tuple[str, str, int]]:
        """
        Scan text for secrets and PII

        Returns:
            List of (secret_type, matched_text, position) tuples
        """
        findings = []

        # Scan for API keys
        for key_type, pattern in cls.PATTERNS.items():
            for match in pattern.finditer(text):
                findings.append((key_type, match.group(), match.start()))

        # Scan for PII
        for pii_type, pattern in cls.PII_PATTERNS.items():
            for match in pattern.finditer(text):
                findings.append((pii_type, match.group(), match.start()))

        return findings

    @classmethod
    def sanitize(cls, text: str, redact_with: str = "[REDACTED]") -> str:
        """
        Remove all detected secrets from text

        Args:
            text: Text to sanitize
            redact_with: Replacement string (default: [REDACTED])

        Returns:
            Sanitized text with secrets replaced
        """
        if not text:
            return text

        sanitized = text

        # Replace API keys
        for key_type, pattern in cls.PATTERNS.items():
            sanitized = pattern.sub(f"{redact_with}_{key_type.upper()}", sanitized)

        # Replace PII (but keep structure for readability)
        for pii_type, pattern in cls.PII_PATTERNS.items():
            if pii_type == "email":
                # Keep domain for context: user@example.com -> [REDACTED]@example.com
                sanitized = re.sub(
                    r"\b([A-Za-z0-9._%+-]+)@([A-Za-z0-9.-]+\.[A-Z|a-z]{2,})\b",
                    r"[REDACTED]@\2",
                    sanitized
                )
            elif pii_type == "credit_card":
                # Keep last 4 digits: 1234-5678-9012-3456 -> ****-****-****-3456
                sanitized = re.sub(
                    r"\b(\d{4})[\s-]?(\d{4})[\s-]?(\d{4})[\s-]?(\d{4})\b",
                    r"****-****-****-\4",
                    sanitized
                )
            else:
                sanitized = pattern.sub(f"{redact_with}_{pii_type.upper()}", sanitized)

        return sanitized

    @classmethod
    def has_secrets(cls, text: str) -> bool:
        """Quick check if text contains any secrets"""
        return len(cls.scan(text)) > 0

    @classmethod
    def get_secret_stats(cls, text: str) -> dict:
        """Get statistics about secrets in text"""
        findings = cls.scan(text)

        stats = {
            "total_secrets": len(findings),
            "by_type": {}
        }

        for secret_type, _, _ in findings:
            stats["by_type"][secret_type] = stats["by_type"].get(secret_type, 0) + 1

        return stats


# Convenience functions
def sanitize_text(text: str) -> str:
    """Quick sanitization function"""
    return SecretScanner.sanitize(text)


def has_secrets(text: str) -> bool:
    """Quick check for secrets"""
    return SecretScanner.has_secrets(text)


if __name__ == "__main__":
    # Test cases
    test_texts = [
        "My API key is sk-proj-abcd1234efgh5678ijkl9012mnop3456qrst7890uvwx1234yz",
        "Contact me at john.doe@example.com or call 555-123-4567",
        "Credit card: 1234-5678-9012-3456",
        "Bearer token: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dozjgNryP4J3jVmNHl0w5N_XgL0n3I9PlFUP0THsR8U",
    ]

    print("SECRET SCANNER TESTS\n" + "=" * 70)

    for text in test_texts:
        print(f"\nOriginal: {text}")
        sanitized = SecretScanner.sanitize(text)
        print(f"Sanitized: {sanitized}")
        stats = SecretScanner.get_secret_stats(text)
        print(f"Stats: {stats}")
        print("-" * 70)
