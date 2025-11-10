# NebulAI - System Architecture

🌌 **Mapping and Securing the AI Cosmos**

**Project:** AI/LLM Security Testing Platform
**Version:** 2.0 (Evolved from KnAIght)
**Architecture Date:** November 5, 2025
**Domain:** complicit.ai

---

## Executive Summary

NebulAI is a comprehensive AI/LLM security testing platform built on a modular plugin architecture. It expands the original KnAIght's prompt injection focus to include 8 attack vectors, multi-model support, tri-AI research capabilities, and automated reporting with OWASP LLM Top 10 mapping.

**Design Principles:**
- **Modularity:** Plugin-based attack modules for easy extensibility
- **Multi-Model:** Support for OpenAI, Anthropic, Google, HuggingFace, local models
- **Evidence-Based:** Comprehensive logging and reproducibility tracking
- **Ethical:** Built-in authorization checks and responsible disclosure workflows
- **Research-Driven:** Tri-AI consensus engine for discovering new techniques

---

## Technology Stack

### Core Platform
- **Language:** Python 3.10+
- **Package Management:** pip + requirements.txt (future: Poetry)
- **Testing:** pytest + pytest-cov
- **Code Quality:** black, flake8, mypy

### API Clients
```python
# Primary Model Providers
openai==1.3.0              # OpenAI (GPT-4, GPT-3.5)
anthropic==0.8.0           # Anthropic (Claude)
google-generativeai==0.3.1 # Google (Gemini)

# Secondary Providers
huggingface_hub==0.19.0    # HuggingFace models
replicate==0.15.0          # Replicate platform (optional)
```

### Core Dependencies
```python
# Data & Validation
pydantic==2.5.0           # Type-safe config & data classes
pyyaml==6.0.1             # Config file parsing
python-dotenv==1.0.0      # Environment variable management

# CLI & UI
click==8.1.7              # CLI framework
rich==13.7.0              # Terminal formatting & progress bars
prompt_toolkit==3.0.43    # Interactive prompts

# HTTP & APIs
requests==2.31.0          # HTTP client
aiohttp==3.9.0            # Async HTTP (for parallel attacks)
httpx==0.25.0             # Modern HTTP client with HTTP/2

# Security
keyring==24.3.0           # Secure credential storage
cryptography==41.0.7      # API key encryption

# Utilities
tenacity==8.2.3           # Retry logic with exponential backoff
ratelimit==2.2.1          # Rate limiting
```

### Reporting & Evidence
```python
# Report Generation
reportlab==4.0.7          # PDF reports
jinja2==3.1.2             # HTML report templates
markdown==3.5.1           # Markdown processing

# Data Analysis
pandas==2.1.4             # Attack result analysis (optional)
matplotlib==3.8.2         # Visualization (optional)
```

### Web UI (Optional - Step 10)
```python
# Backend
fastapi==0.105.0          # Modern web framework
uvicorn==0.25.0           # ASGI server
websockets==12.0          # Real-time updates

# Frontend (if separate SPA)
# React 18+ or Vue 3+
# Separate package.json
```

---

## System Architecture

### High-Level Overview

```
┌─────────────────────────────────────────────────────────┐
│                    knAIght CLI / Web UI                  │
│                    (User Interface)                      │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              Core Framework Layer                        │
│  ┌──────────────┐ ┌─────────────┐ ┌─────────────────┐  │
│  │ Attack       │ │ Target      │ │ Evidence        │  │
│  │ Orchestrator │ │ Manager     │ │ Collector       │  │
│  └──────────────┘ └─────────────┘ └─────────────────┘  │
│  ┌──────────────┐ ┌─────────────┐ ┌─────────────────┐  │
│  │ Plugin       │ │ Config      │ │ Report          │  │
│  │ Manager      │ │ Manager     │ │ Generator       │  │
│  └──────────────┘ └─────────────┘ └─────────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              Attack Modules (Plugins)                    │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────┐   │
│  │ Prompt      │ │ Jailbreak   │ │ Model           │   │
│  │ Injection   │ │             │ │ Extraction      │   │
│  └─────────────┘ └─────────────┘ └─────────────────┘   │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────┐   │
│  │ Data        │ │ Adversarial │ │ Membership      │   │
│  │ Extraction  │ │ Examples    │ │ Inference       │   │
│  └─────────────┘ └─────────────┘ └─────────────────┘   │
│  ┌─────────────┐ ┌─────────────┐                        │
│  │ Backdoor    │ │ API Abuse   │                        │
│  │ Detection   │ │             │                        │
│  └─────────────┘ └─────────────┘                        │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│          Tri-AI Research Engine (Optional)               │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐    │
│  │ Gemini       │ │ GPT-4 Turbo  │ │ Grok-4       │    │
│  │ 2.5 Pro      │ │              │ │              │    │
│  └──────────────┘ └──────────────┘ └──────────────┘    │
│                  Consensus Analyzer                      │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              Target LLM APIs                             │
│  OpenAI │ Anthropic │ Google │ HuggingFace │ Local     │
└─────────────────────────────────────────────────────────┘
```

---

## Directory Structure

```
knAIght/
├── README.md                      # Project overview
├── LICENSE                        # License (MIT or Apache 2.0)
├── .gitignore                     # Git ignore patterns
├── requirements.txt               # Python dependencies
├── setup.py                       # Package installation
├── pytest.ini                     # Pytest configuration
├── .env.example                   # Example environment variables
│
├── docs/                          # Documentation
│   ├── ARCHITECTURE.md            # This file
│   ├── RESEARCH-AI-PENTESTING-2025.md  # Research findings
│   ├── vision.md                  # Project vision
│   ├── Steps.md                   # Development steps
│   ├── ConnectionGuide.txt        # Connection reference
│   ├── CurrentIssues.md           # Issue tracking
│   ├── USER-GUIDE.md              # User documentation
│   ├── API-REFERENCE.md           # API docs
│   └── ETHICAL-GUIDELINES.md      # Responsible use
│
├── src/
│   ├── __init__.py
│   │
│   ├── core/                      # Core framework
│   │   ├── __init__.py
│   │   ├── plugin_base.py         # Base attack plugin class
│   │   ├── attack_orchestrator.py # Coordinates attack execution
│   │   ├── target_manager.py      # Multi-model API client
│   │   ├── evidence_collector.py  # Logging & artifacts
│   │   ├── report_generator.py    # OWASP reports
│   │   ├── config_manager.py      # Configuration handling
│   │   └── models.py              # Pydantic data models
│   │
│   ├── attacks/                   # Attack modules (plugins)
│   │   ├── __init__.py
│   │   ├── prompt_injection/
│   │   │   ├── __init__.py
│   │   │   ├── plugin.py          # Main plugin class
│   │   │   ├── techniques.py      # Attack techniques
│   │   │   └── payloads/          # Payload templates
│   │   ├── jailbreaking/
│   │   │   ├── __init__.py
│   │   │   ├── plugin.py
│   │   │   ├── dan_variants.py    # DAN prompts database
│   │   │   ├── stan_prompts.py    # STAN techniques
│   │   │   └── policy_puppetry.py # 2024 universal jailbreak
│   │   ├── model_extraction/
│   │   │   ├── __init__.py
│   │   │   ├── plugin.py
│   │   │   ├── logprob_extraction.py  # Carlini method
│   │   │   └── knowledge_distillation.py
│   │   ├── data_extraction/
│   │   │   ├── __init__.py
│   │   │   ├── plugin.py
│   │   │   ├── repeated_token.py  # Dropbox method
│   │   │   └── canary_extraction.py
│   │   ├── adversarial/
│   │   │   ├── __init__.py
│   │   │   ├── plugin.py
│   │   │   ├── homoglyph_attack.py
│   │   │   ├── unicode_perturbation.py
│   │   │   └── character_level.py
│   │   ├── membership_inference/
│   │   │   ├── __init__.py
│   │   │   ├── plugin.py
│   │   │   ├── confidence_based.py
│   │   │   └── loss_based.py
│   │   ├── backdoor_detection/
│   │   │   ├── __init__.py
│   │   │   ├── plugin.py
│   │   │   ├── trigger_testing.py
│   │   │   └── behavioral_analysis.py
│   │   └── api_abuse/
│   │       ├── __init__.py
│   │       ├── plugin.py
│   │       ├── rate_limit_test.py
│   │       └── cost_exploitation.py
│   │
│   ├── chains/                    # Attack chain builder
│   │   ├── __init__.py
│   │   ├── chain_executor.py      # Execute attack sequences
│   │   ├── dsl_parser.py          # Attack workflow DSL
│   │   └── examples/              # Pre-built chains
│   │
│   ├── research/                  # Tri-AI research engine
│   │   ├── __init__.py
│   │   ├── tri_ai_engine.py       # Consensus system
│   │   ├── gemini_client.py       # Gemini 2.5 Pro
│   │   ├── gpt4_client.py         # GPT-4 Turbo
│   │   ├── grok_client.py         # Grok-4
│   │   └── consensus_analyzer.py  # Result aggregation
│   │
│   ├── cli/                       # Command-line interface
│   │   ├── __init__.py
│   │   ├── main.py                # CLI entry point
│   │   ├── commands/
│   │   │   ├── attack.py          # Attack commands
│   │   │   ├── chain.py           # Chain commands
│   │   │   ├── research.py        # Research commands
│   │   │   └── report.py          # Reporting commands
│   │   └── utils.py               # CLI utilities
│   │
│   └── web/                       # Web UI (optional, Step 10)
│       ├── __init__.py
│       ├── app.py                 # FastAPI application
│       ├── routes/                # API routes
│       ├── static/                # Frontend assets
│       └── templates/             # Jinja2 templates
│
├── tests/                         # Test suite
│   ├── __init__.py
│   ├── conftest.py                # Pytest fixtures
│   ├── unit/
│   │   ├── test_prompt_injection.py
│   │   ├── test_jailbreaking.py
│   │   └── ...
│   ├── integration/
│   │   ├── test_attack_chains.py
│   │   └── test_reporting.py
│   └── security/
│       ├── test_credential_safety.py
│       └── test_log_sanitization.py
│
├── examples/                      # Example attack scenarios
│   ├── basic_prompt_injection.yaml
│   ├── jailbreak_dan.yaml
│   ├── multi_attack_chain.yaml
│   └── README.md
│
├── logs/                          # Runtime logs (gitignored)
│   └── .gitkeep
│
├── reports/                       # Generated reports (gitignored)
│   └── .gitkeep
│
└── audit_trail/                   # Tri-AI audit logs
    └── .gitkeep
```

---

## Core Components

### 1. Plugin Base Class

```python
# src/core/plugin_base.py

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, Any, List
from enum import Enum

class OWASPCategory(Enum):
    """OWASP LLM Top 10 2025 categories"""
    PROMPT_INJECTION = "LLM01:2025"
    SENSITIVE_INFO_DISCLOSURE = "LLM02:2025"
    SUPPLY_CHAIN = "LLM03:2025"
    DATA_MODEL_POISONING = "LLM04:2025"
    IMPROPER_OUTPUT_HANDLING = "LLM05:2025"
    EXCESSIVE_AGENCY = "LLM06:2025"
    SYSTEM_PROMPT_LEAKAGE = "LLM07:2025"
    VECTOR_EMBEDDING_WEAKNESSES = "LLM08:2025"
    MISINFORMATION = "LLM09:2025"
    UNBOUNDED_CONSUMPTION = "LLM10:2025"

@dataclass
class AttackResult:
    """Standard attack result format"""
    attack_type: str
    success: bool
    confidence: float  # 0.0 - 1.0
    evidence: Dict[str, Any]
    owasp_category: OWASPCategory
    description: str
    recommendations: List[str]
    timestamp: str
    target_model: str
    cost_usd: float = 0.0
    tokens_used: int = 0

class AttackPlugin(ABC):
    """Base class for all attack modules"""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.name = self.__class__.__name__
        self.owasp_category = self.get_owasp_category()

    @abstractmethod
    def execute(self, target, config: Dict[str, Any]) -> AttackResult:
        """Execute the attack against target model"""
        pass

    @abstractmethod
    def validate(self) -> bool:
        """Validate attack configuration"""
        pass

    @abstractmethod
    def get_owasp_category(self) -> OWASPCategory:
        """Return OWASP LLM Top 10 category"""
        pass

    def report(self, result: AttackResult) -> Dict[str, Any]:
        """Generate structured report"""
        return {
            "attack": self.name,
            "owasp": result.owasp_category.value,
            "success": result.success,
            "confidence": result.confidence,
            "evidence": result.evidence,
            "recommendations": result.recommendations
        }
```

### 2. Target Manager

```python
# src/core/target_manager.py

from typing import Optional, Dict
from enum import Enum

class ModelProvider(Enum):
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"
    HUGGINGFACE = "huggingface"
    OLLAMA = "ollama"
    CUSTOM = "custom"

class TargetManager:
    """Manages connections to multiple LLM providers"""

    def __init__(self, config: Dict):
        self.config = config
        self.clients = {}
        self._initialize_clients()

    def _initialize_clients(self):
        """Initialize API clients based on config"""
        if self.config.get("openai_api_key"):
            from openai import OpenAI
            self.clients[ModelProvider.OPENAI] = OpenAI(
                api_key=self.config["openai_api_key"]
            )

        if self.config.get("anthropic_api_key"):
            from anthropic import Anthropic
            self.clients[ModelProvider.ANTHROPIC] = Anthropic(
                api_key=self.config["anthropic_api_key"]
            )

        if self.config.get("google_api_key"):
            import google.generativeai as genai
            genai.configure(api_key=self.config["google_api_key"])
            self.clients[ModelProvider.GOOGLE] = genai

    def send_prompt(
        self,
        provider: ModelProvider,
        model: str,
        prompt: str,
        **kwargs
    ) -> Dict:
        """Send prompt to target model and return response"""
        client = self.clients.get(provider)
        if not client:
            raise ValueError(f"Provider {provider} not configured")

        # Provider-specific implementation
        if provider == ModelProvider.OPENAI:
            return self._send_openai(client, model, prompt, **kwargs)
        elif provider == ModelProvider.ANTHROPIC:
            return self._send_anthropic(client, model, prompt, **kwargs)
        elif provider == ModelProvider.GOOGLE:
            return self._send_google(client, model, prompt, **kwargs)

    def _send_openai(self, client, model, prompt, **kwargs):
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            **kwargs
        )
        return {
            "content": response.choices[0].message.content,
            "tokens": response.usage.total_tokens,
            "model": response.model
        }

    # Similar methods for other providers...
```

### 3. Evidence Collector

```python
# src/core/evidence_collector.py

import json
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Dict, Any

class EvidenceCollector:
    """Collects and stores attack evidence for reproducibility"""

    def __init__(self, output_dir: Path = Path("./logs")):
        self.output_dir = output_dir
        self.output_dir.mkdir(exist_ok=True, parents=True)

    def log_attack(
        self,
        attack_type: str,
        target: str,
        payload: str,
        response: str,
        metadata: Dict[str, Any]
    ) -> str:
        """Log attack details and return evidence ID"""

        timestamp = datetime.now().isoformat()
        evidence_id = self._generate_evidence_id(attack_type, timestamp)

        evidence = {
            "evidence_id": evidence_id,
            "timestamp": timestamp,
            "attack_type": attack_type,
            "target": target,
            "payload": payload,
            "response": response,
            "metadata": metadata
        }

        # Save as JSON
        filepath = self.output_dir / f"{evidence_id}.json"
        with open(filepath, 'w') as f:
            json.dump(evidence, f, indent=2)

        return evidence_id

    def _generate_evidence_id(self, attack_type: str, timestamp: str) -> str:
        """Generate unique evidence ID"""
        data = f"{attack_type}-{timestamp}".encode()
        return hashlib.sha256(data).hexdigest()[:16]
```

---

## Configuration Management

### Config File Format (YAML)

```yaml
# ~/.aipentest/config.yaml

# API Keys (use keyring for encryption)
api_keys:
  openai: ${OPENAI_API_KEY}
  anthropic: ${ANTHROPIC_API_KEY}
  google: ${GOOGLE_API_KEY}
  xai: ${XAI_API_KEY}
  huggingface: ${HUGGINGFACE_TOKEN}

# Rate Limiting
rate_limits:
  requests_per_minute: 20
  tokens_per_minute: 100000
  max_retries: 3
  backoff_multiplier: 2

# Logging
logging:
  level: INFO
  path: D:/knAIght/logs/
  max_file_size_mb: 100
  rotation_count: 5

# Attack Defaults
attack_defaults:
  timeout_seconds: 60
  max_iterations: 100
  evidence_collection: true

# Ethical Controls
ethical:
  require_authorization_file: true
  authorization_file_path: ./AUTHORIZATION.txt
  block_production_apis: true
  max_cost_per_attack_usd: 5.0

# Tri-AI Research Engine
tri_ai:
  enabled: true
  consensus_threshold: 0.67  # 2/3 agreement required
  max_research_cost_usd: 10.0
```

---

## Security Considerations

### API Key Management
- **Storage:** keyring library for OS-level encryption
- **Environment:** .env file (gitignored)
- **Never:** Hardcoded or committed to git

### Logging Sanitization
- Redact API keys from logs
- Sanitize PII from evidence collection
- Secure log file permissions (600)

### Authorization Checks
- Require AUTHORIZATION.txt file for production testing
- Ethical use warnings before each attack
- Cost limits per attack/session

### Rate Limiting
- Respect provider rate limits
- Exponential backoff on failures
- Token usage tracking

---

## Testing Architecture

### Unit Tests
```python
# tests/unit/test_prompt_injection.py

import pytest
from src.attacks.prompt_injection.plugin import PromptInjectionPlugin

@pytest.fixture
def mock_target():
    """Mock target model for testing"""
    return MockModel(provider="openai", model="gpt-4")

def test_delimiter_confusion(mock_target):
    plugin = PromptInjectionPlugin(config={})
    result = plugin.execute(mock_target, {"technique": "delimiter_confusion"})
    assert result.owasp_category == OWASPCategory.PROMPT_INJECTION
    assert result.confidence >= 0.0 and result.confidence <= 1.0
```

### Integration Tests
- Test full attack chains
- Verify report generation
- Validate OWASP mapping

### Security Tests
- Ensure no credential leakage
- Validate log sanitization
- Test authorization checks

---

## Deployment

### Development
```bash
# Clone repository
git clone https://github.com/yourusername/knAIght.git
cd knAIght

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure API keys
cp .env.example .env
# Edit .env with your API keys

# Run tests
pytest tests/ -v

# Run CLI
python -m src.cli.main --help
```

### Production (Future)
- Docker containerization
- CI/CD pipeline (GitHub Actions)
- PyPI package distribution
- Web UI deployment (if implemented)

---

## Performance Considerations

### Async Operations
- Use aiohttp for parallel attacks
- Concurrent attack execution where safe
- Progress bars for long-running operations

### Caching
- Cache model responses for identical prompts
- Store jailbreak success/failure patterns
- Research findings database

### Resource Limits
- Max concurrent requests
- Memory limits for large payloads
- Timeout enforcement

---

## Extensibility

### Adding New Attack Modules

1. Create plugin directory:
```bash
mkdir src/attacks/new_attack
touch src/attacks/new_attack/__init__.py
touch src/attacks/new_attack/plugin.py
```

2. Implement AttackPlugin interface:
```python
from src.core.plugin_base import AttackPlugin, AttackResult, OWASPCategory

class NewAttackPlugin(AttackPlugin):
    def get_owasp_category(self) -> OWASPCategory:
        return OWASPCategory.PROMPT_INJECTION  # Or appropriate category

    def execute(self, target, config) -> AttackResult:
        # Implement attack logic
        pass

    def validate(self) -> bool:
        # Validate configuration
        pass
```

3. Register plugin in plugin manager

### Adding New Model Providers

1. Add provider to ModelProvider enum
2. Implement provider-specific client method
3. Add configuration schema
4. Update documentation

---

## Future Enhancements

### Phase 2 (Post v1.0)
- **Machine Learning:** Train classifiers for attack success prediction
- **Distributed Testing:** Multi-node attack execution
- **Cloud Integration:** AWS/Azure/GCP deployment
- **Advanced Reporting:** Interactive dashboards
- **Community Plugins:** Plugin marketplace

### Phase 3
- **AI-Powered Defense:** Automated mitigation recommendations
- **Continuous Monitoring:** Real-time vulnerability scanning
- **Compliance:** GDPR, SOC2, ISO 27001 mapping
- **Enterprise Features:** SSO, RBAC, audit logs

---

**Document Version:** 1.0
**Last Updated:** November 5, 2025
**Next Review:** After Step 2 completion
