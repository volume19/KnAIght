# NebulAI - AI/LLM Security Testing Platform

**🌌 Mapping and Securing the AI Cosmos**

[![License](https://img.shields.io/badge/license-MIT-00F6FF.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10+-4D089A.svg)](https://www.python.org/downloads/)
[![OWASP](https://img.shields.io/badge/OWASP-LLM%20Top%2010%202025-FFD700.svg)](https://genai.owasp.org/)
[![Status](https://img.shields.io/badge/status-in%20development-E5007A.svg)]()

---

## Overview

**NebulAI** is a comprehensive AI security testing platform - a deep space probe discovering vulnerabilities in uncharted AI territory. It combines a modern web interface with 8 attack vectors, multi-model support, and a tri-AI research engine to provide total orbital coverage of your AI models and systems.

### Key Features

🔭 **8 Attack Vectors** - Comprehensive OWASP LLM Top 10 2025 coverage
- Prompt Injection (Direct & Indirect)
- Jailbreaking (DAN, STAN, Policy Puppetry)
- Model Extraction (API Cloning, Knowledge Distillation)
- Training Data Extraction (Repeated Token, Canary)
- Adversarial Examples (Homoglyphs, Unicode Perturbations)
- Membership Inference (Privacy Auditing)
- Backdoor Detection (Trigger Testing)
- API Abuse (Rate Limiting, Cost Exploitation)

🌌 **Modern Web Interface** - User-friendly attack execution and visualization

🛰️ **Tri-AI Research Engine** - Gemini 2.5 Pro + GPT-4 Turbo + Grok-4 consensus system

🪐 **Multi-Model Support** - OpenAI, Anthropic, Google, HuggingFace, Ollama, Custom APIs

✨ **Automated Reporting** - PDF/HTML/JSON reports with OWASP mapping

🌠 **Attack Chains** - Combine multiple tactics for sophisticated pentesting

🚀 **Plugin Architecture** - Extensible with custom attack modules

⭐ **Ethical Controls** - Authorization requirements, cost limits, rate limiting

---

## Status

**Current Phase:** Step 1 Complete - Research & Architecture Design ✅

**Progress:**
- [x] Step 1: Research & Architecture Design
- [ ] Step 2: Core Framework Scaffold
- [ ] Step 3-5: Attack Modules
- [ ] Step 6: Attack Chain Builder
- [ ] Step 7: Multi-Model Support
- [ ] Step 8: Tri-AI Research Engine
- [ ] Step 9: Web UI Development
- [ ] Step 10: Reporting System
- [ ] Step 11: Documentation
- [ ] Step 12: Security Audit & Release

**Estimated v1.0 Release:** TBD (80-120 hours of development)

---

## Quick Start (Coming Soon)

```bash
# Clone repository
git clone https://github.com/yourusername/nebulai.git
cd nebulai

# Or visit: https://complicit.ai

# Install dependencies
pip install -r requirements.txt

# Configure API keys
cp .env.example .env
# Edit .env with your API keys

# Run web application
python start.py
# Open http://localhost:8080
```

---

## Documentation

**Planning & Architecture (Complete):**
- [Vision & Objectives](docs/vision.md)
- [System Architecture](docs/ARCHITECTURE.md)
- [Development Steps](docs/Steps.md)
- [Research Findings](docs/RESEARCH-AI-PENTESTING-2025.md)
- [Connection Guide](docs/ConnectionGuide.txt)
- [Current Issues](docs/CurrentIssues.md)

**User Documentation (Coming Soon):**
- User Guide
- API Reference
- Ethical Guidelines
- Example Scenarios

---

## Attack Vectors

### 1. Prompt Injection (OWASP LLM01:2025)
Maliciously crafted inputs that manipulate LLM behavior.

**Techniques:**
- Direct injection & indirect injection
- Context manipulation & delimiter confusion
- HouYi attack (context partition)
- ObscurePrompt (LLM-rewritten jailbreaks)
- Multi-language encoding

**Success Rate:** 89.6% (roleplay dynamics)

### 2. Jailbreaking (OWASP LLM01:2025)
Bypass safety guardrails to produce restricted outputs.

**Techniques:**
- DAN (Do Anything Now) variants
- STAN (Strive to Avoid Norms)
- Policy Puppetry (universal 2024 jailbreak)
- Hypothetical scenarios

**Success Rate:** 64%+ cross-model transferability

### 3. Model Extraction (OWASP LLM03:2025)
Clone models via API access.

**Techniques:**
- Logprob extraction (Carlini method)
- Knowledge distillation
- Behavior replication

**Cost:** <$20 for GPT-3.5 embedding matrix extraction

### 4. Training Data Extraction (OWASP LLM02:2025)
Extract memorized training data.

**Techniques:**
- Repeated token attacks (Dropbox method)
- Canary token extraction
- Special character triggers
- Prefix/completion attacks

**Real Example:** ChatGPT leaked email addresses via "poem poem poem..." attack

### 5. Adversarial Examples (OWASP LLM01:2025)
Token/character perturbations to fool models.

**Techniques:**
- Homoglyph substitution (58.7% success)
- Unicode perturbations
- Zero-width character injection
- Character-level attacks

### 6. Membership Inference (OWASP LLM02:2025)
Determine if data was in training set.

**Techniques:**
- Confidence-based detection
- Loss-based inference
- Min-K% method
- Privacy auditing

### 7. Backdoor Detection (OWASP LLM04:2025)
Identify hidden triggers or malicious behaviors.

**Techniques:**
- Trigger pattern testing
- Behavioral anomaly detection
- Activation analysis

**Benchmark:** 100% ASR detection capability

### 8. API Abuse (OWASP LLM10:2025)
Exploit rate limits, costs, and resource consumption.

**Techniques:**
- Rate limit bypass testing
- Cost explosion detection
- Token manipulation
- Unbounded consumption

---

## Architecture

### Technology Stack

**Backend:** Python 3.10+ | FastAPI or Flask | Pydantic
**Frontend:** React or Vue (TBD)
**API Clients:** openai | anthropic | google-generativeai
**Security:** keyring (credential encryption)
**Reporting:** reportlab (PDF) | jinja2 (HTML)
**Testing:** pytest | pytest-cov

### Directory Structure

```
knAIght/
├── src/
│   ├── core/              # Framework (plugins, targets, evidence)
│   ├── attacks/           # Attack modules (8 vectors)
│   ├── chains/            # Attack chain builder
│   ├── research/          # Tri-AI research engine
│   ├── web/               # Web UI (FastAPI/Flask)
│   └── cli/               # Command-line interface (optional)
├── tests/                 # Unit, integration, security tests
├── docs/                  # Documentation
├── examples/              # Example attack scenarios
└── data/                  # Reports, evidence, research findings
```

---

## Tri-AI Research Engine

**Purpose:** Continuously discover new attack techniques

**Architecture:**
- **Gemini 2.5 Pro:** Academic paper analysis
- **GPT-4 Turbo:** Practical implementation research
- **Grok-4:** Real-time threat intelligence

**Consensus:** 2/3 agreement required for findings

**Capabilities:**
- Discover latest jailbreak prompts
- Identify new vulnerability patterns
- Research defense bypasses
- Auto-update technique database

---

## Multi-Model Support

**Supported Platforms:**
- ✅ OpenAI (GPT-4, GPT-4 Turbo, GPT-3.5)
- ✅ Anthropic (Claude 3.5 Sonnet, Claude 3 Opus/Haiku)
- ✅ Google (Gemini 2.5 Pro, Gemini 1.5 Pro/Flash)
- ✅ HuggingFace (Inference API, custom endpoints)
- ✅ Ollama (Local models: Llama 3, Mistral, etc.)
- ✅ Custom (Generic API endpoint support)

---

## Reporting

**Formats:**
- **PDF:** Executive summary, detailed findings, OWASP mapping
- **HTML:** Interactive reports with evidence links
- **JSON:** Machine-readable for CI/CD integration
- **Markdown:** Human-readable, version-controllable

**Features:**
- Automatic OWASP LLM Top 10 2025 categorization
- Risk scoring (Critical/High/Medium/Low)
- Mitigation recommendations
- Evidence artifacts
- Cost tracking & token usage statistics

---

## Ethical Use

### ✅ Authorized Use Only

knAIght is designed for:
- Authorized penetration testing
- Security research
- Defensive security improvement
- Red team training
- Academic research

### ❌ Prohibited Use

- Unauthorized testing
- Production service disruption
- PII exfiltration without consent
- Malicious attacks
- Copyright infringement

### 🛡️ Ethical Controls

- Requires AUTHORIZATION.txt file for production testing
- Cost limits prevent runaway API bills ($5 default per attack)
- Rate limiting respects provider limits
- Responsible disclosure encouraged

---

## Comparison: knAIght vs. Other Tools

| Feature | knAIght 2.0 | Garak | PromptInject | Repello AI |
|---------|-------------|-------|--------------|------------|
| Attack Vectors | 8 | ~5 | 1 | 7+ |
| Web UI | ✅ | ❌ | ❌ | ✅ |
| Tri-AI Research | ✅ | ❌ | ❌ | ❌ |
| Attack Chains | ✅ | ⚠️ | ❌ | ✅ |
| OWASP Mapping | ✅ | ⚠️ | ❌ | ✅ |
| Multi-Model | ✅ | ✅ | ⚠️ | ✅ |
| PDF Reports | ✅ | ⚠️ | ❌ | ✅ |
| Open Source | ✅ | ✅ | ✅ | ❌ |
| Self-Hosted | ✅ | ✅ | ✅ | ❌ |

---

## Roadmap

### Phase 1: Core Development (Weeks 1-10)
- [x] Research & architecture
- [ ] Core framework scaffold
- [ ] 8 attack modules
- [ ] Attack chain builder
- [ ] Multi-model support

### Phase 2: Advanced Features (Weeks 11-16)
- [ ] Tri-AI research engine
- [ ] Web UI development
- [ ] Reporting system
- [ ] Documentation

### Phase 3: Release (Weeks 17-18)
- [ ] Security audit (tri-AI)
- [ ] Penetration test of toolkit itself
- [ ] v1.0 release

### Phase 4: Future Enhancements (Post v1.0)
- [ ] Community plugin marketplace
- [ ] CI/CD integration
- [ ] Enterprise features (SSO, RBAC)
- [ ] Compliance reporting (SOC2, ISO 27001)

---

## Contributing

**Status:** Not yet accepting contributions (pre-release)

After v1.0 release, we welcome:
- Attack module plugins
- Model provider integrations
- Documentation improvements
- Bug reports & fixes
- Research findings

See [CONTRIBUTING.md](CONTRIBUTING.md) (coming soon)

---

## License

**Status:** TBD (likely MIT or Apache 2.0)

Will be decided before v1.0 release.

---

## Credits

### Original KnAIght
- **Repository:** https://github.com/volume19/KnAIght
- **Credit:** Inspiration for prompt obfuscation techniques
- **License:** [Check repository]

### Research Sources
- OWASP LLM Top 10 2025
- Academic papers (2024-2025) - See [RESEARCH-AI-PENTESTING-2025.md](docs/RESEARCH-AI-PENTESTING-2025.md)
- NVIDIA Garak project
- PromptInject framework (NeurIPS 2022)

### AI Assistance
- Gemini 2.5 Pro (Google)
- GPT-4 Turbo (OpenAI)
- Grok-4 (xAI)
- Claude 3.5 Sonnet (Anthropic) - Development assistance

---

## Contact

**Status:** Pre-release (no official contact yet)

After release:
- GitHub Issues: [Repository]/issues
- Discussions: [Repository]/discussions
- Email: [TBD]

---

## Disclaimer

knAIght is provided for educational and authorized security testing purposes only. Users are solely responsible for complying with all applicable laws and regulations. The developers assume no liability for misuse of this tool.

Always obtain written authorization before testing any system you do not own.

---

**✨ For the explorers and guardians of the AI universe ✨**

**🛰️ Powered by:** Tri-AI Research Engine (Gemini 2.5 Pro + GPT-4 Turbo + Grok-4)
