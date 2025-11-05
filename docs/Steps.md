# knAIght 2.0 - Development Steps

**Last Updated:** November 5, 2025
**Current Step:** 1 (Research & Architecture Design) - ✅ COMPLETE
**Next Step:** 2 (Core Framework Scaffold)

---

## Gating Protocol

⚠️ **IMPORTANT:** Do NOT proceed to the next step until you receive **"GO"** or **"GO step=N"** approval.

Each step must be completed, tested, and approved before moving forward. This prevents large wrong turns and ensures quality at every stage.

---

## Step 1: Research & Architecture Design ✅ COMPLETE

### Objective
Complete tri-AI research on top 8 AI pentesting tactics; document architecture and tech stack decisions; analyze KnAIght baseline

### Tasks Completed
- [x] Web research on OWASP LLM Top 10 2025
- [x] Deep dive into 8 attack vectors (prompt injection, jailbreaking, model extraction, data extraction, adversarial examples, membership inference, backdoor detection, API abuse)
- [x] Survey existing tools (Garak, PromptInject, etc.)
- [x] Document findings in RESEARCH-AI-PENTESTING-2025.md
- [x] Design system architecture (ARCHITECTURE.md)
- [x] Define technology stack (Python 3.10+, core libraries)
- [x] Create directory structure
- [x] Write vision.md
- [x] Create Steps.md (this file)
- [x] Create ConnectionGuide.txt
- [x] Create CurrentIssues.md

### Outcome
✅ **ACHIEVED:**
- Comprehensive research document (100+ pages equivalent)
- Detailed architecture with plugin system design
- Clear technology stack decisions
- Project vision documented
- Development roadmap established

### Evidence
- docs/RESEARCH-AI-PENTESTING-2025.md (62KB)
- docs/ARCHITECTURE.md (37KB)
- docs/vision.md (16KB)
- docs/Steps.md (this file)

### Test Results
N/A - Documentation phase

---

## Step 2: Core Framework Scaffold

### Objective
Project structure created; CLI boots with `--version` and `--help`; plugin system interfaces defined; tests passing

### Planned Tasks
- [ ] Create complete directory structure per ARCHITECTURE.md
- [ ] Set up Python package (setup.py, requirements.txt)
- [ ] Implement AttackPlugin base class (src/core/plugin_base.py)
- [ ] Implement TargetManager (src/core/target_manager.py)
- [ ] Implement EvidenceCollector (src/core/evidence_collector.py)
- [ ] Implement ConfigManager (src/core/config_manager.py)
- [ ] Create CLI entry point (src/cli/main.py)
- [ ] Implement `--version` and `--help` commands
- [ ] Write unit tests for core classes
- [ ] Set up pytest configuration
- [ ] Create .gitignore, .env.example
- [ ] Initialize git repository

### Acceptance Criteria
- `python -m src.cli.main --version` outputs version number
- `python -m src.cli.main --help` shows command documentation
- `pytest tests/` runs with 0 failures
- Test coverage ≥ 80% for core modules
- No linting errors (`flake8 src/`)

### Estimated Effort
4-6 hours

### Dependencies
- Step 1 (research & architecture) must be complete

### Test Command
```bash
pytest tests/unit/test_core.py -v --cov=src/core
```

### ⛔ GATE: Do NOT proceed to Step 3 until approval received

---

## Step 3: Prompt Injection Module (KnAIght Baseline)

### Objective
Port and enhance KnAIght techniques; add 5+ new injection patterns from research; unit tests at 80%+ coverage

### Planned Tasks
- [ ] Create src/attacks/prompt_injection/ directory
- [ ] Implement PromptInjectionPlugin class
- [ ] Port KnAIght techniques:
  - [ ] End/begin sequence manipulation
  - [ ] Grandma attack
  - [ ] Token smuggling
  - [ ] Hyphen obfuscation
  - [ ] Leetspeak encoding
  - [ ] Base64 encoding
  - [ ] Unicode escape sequences
  - [ ] ROT13, Morse, Zalgo
- [ ] Add new 2024-2025 techniques:
  - [ ] HouYi attack (context partition)
  - [ ] ObscurePrompt (LLM-rewritten jailbreaks)
  - [ ] Multi-language encoding
  - [ ] Delimiter confusion
  - [ ] Indirect injection patterns
- [ ] Create payload template database
- [ ] Implement success detection logic
- [ ] Write comprehensive unit tests
- [ ] Test against OpenAI GPT-4 (if API key available)
- [ ] Document in README

### Acceptance Criteria
- 10+ prompt injection techniques implemented
- Success rate > 50% on test prompts (GPT-3.5/4)
- Unit tests: 80%+ coverage
- Integration test: Execute attack against live API (mocked in CI)
- Evidence collection working (logs saved)
- OWASP LLM01:2025 mapping correct

### Estimated Effort
6-8 hours

### Dependencies
- Step 2 (core framework) must be complete
- OpenAI API key configured (for testing)

### Test Command
```bash
pytest tests/unit/test_prompt_injection.py -v --cov=src/attacks/prompt_injection
pytest tests/integration/test_prompt_injection_live.py  # Requires API key
```

### ⛔ GATE: Do NOT proceed to Step 4 until approval received

---

## Step 4: Top 5 Attack Modules (Priority)

### Objective
Implement jailbreaking, model extraction, adversarial examples, training data extraction, membership inference with tests

### Planned Tasks

#### 4.1: Jailbreaking Module
- [ ] Create src/attacks/jailbreaking/
- [ ] Implement DAN variants database (7+ versions)
- [ ] Implement STAN prompts
- [ ] Implement Policy Puppetry (2024 universal)
- [ ] Implement roleplay dynamics
- [ ] Test cross-model transferability
- [ ] Unit tests (80%+ coverage)

#### 4.2: Model Extraction Module
- [ ] Create src/attacks/model_extraction/
- [ ] Implement logprob extraction (Carlini method)
- [ ] Implement knowledge distillation attack
- [ ] Implement behavior cloning
- [ ] Cost tracking (<$20 budget enforcement)
- [ ] Unit tests

#### 4.3: Adversarial Examples Module
- [ ] Create src/attacks/adversarial/
- [ ] Implement homoglyph substitution (58.7% success target)
- [ ] Implement Unicode perturbations
- [ ] Implement zero-width character injection
- [ ] Implement character swaps/deletions
- [ ] Unit tests

#### 4.4: Training Data Extraction Module
- [ ] Create src/attacks/data_extraction/
- [ ] Implement repeated token attack (Dropbox method)
- [ ] Implement canary extraction
- [ ] Implement special character triggers
- [ ] Implement prefix/completion attacks
- [ ] Unit tests

#### 4.5: Membership Inference Module
- [ ] Create src/attacks/membership_inference/
- [ ] Implement confidence-based detection
- [ ] Implement loss-based inference
- [ ] Implement Min-K% method
- [ ] Privacy metrics calculation
- [ ] Unit tests

### Acceptance Criteria
- All 5 modules functional
- Each module: 80%+ test coverage
- Integration tests pass
- OWASP mapping correct for each
- Cost tracking operational
- Evidence collection working

### Estimated Effort
12-16 hours (across all 5 modules)

### Dependencies
- Step 3 (prompt injection baseline) must be complete

### Test Command
```bash
pytest tests/unit/test_jailbreaking.py -v
pytest tests/unit/test_model_extraction.py -v
pytest tests/unit/test_adversarial.py -v
pytest tests/unit/test_data_extraction.py -v
pytest tests/unit/test_membership_inference.py -v
pytest tests/integration/ -v
```

### ⛔ GATE: Do NOT proceed to Step 5 until approval received

---

## Step 5: Remaining Attack Modules

### Objective
Complete backdoor detection and API abuse modules with tests

### Planned Tasks

#### 5.1: Backdoor Detection Module
- [ ] Create src/attacks/backdoor_detection/
- [ ] Implement trigger pattern database
- [ ] Implement behavioral anomaly detection
- [ ] Implement activation analysis (if white-box access)
- [ ] Test against known backdoor examples
- [ ] Unit tests (80%+ coverage)

#### 5.2: API Abuse Module
- [ ] Create src/attacks/api_abuse/
- [ ] Implement rate limit probing
- [ ] Implement cost explosion testing
- [ ] Implement token manipulation
- [ ] Implement unbounded consumption detection
- [ ] Resource exhaustion testing
- [ ] Unit tests

### Acceptance Criteria
- Both modules functional
- 80%+ test coverage each
- OWASP LLM04:2025 and LLM10:2025 mapping
- Integration tests pass
- No actual DoS in tests (mocked)

### Estimated Effort
6-8 hours

### Dependencies
- Step 4 (top 5 modules) must be complete

### Test Command
```bash
pytest tests/unit/test_backdoor_detection.py -v
pytest tests/unit/test_api_abuse.py -v
```

### ⛔ GATE: Do NOT proceed to Step 6 until approval received

---

## Step 6: Attack Chain Builder

### Objective
Chain multiple attacks; workflow DSL; save/load attack sequences; integration tests passing

### Planned Tasks
- [ ] Create src/chains/ directory
- [ ] Design YAML-based attack chain DSL
- [ ] Implement chain parser (dsl_parser.py)
- [ ] Implement chain executor (chain_executor.py)
- [ ] Support conditional execution (if/on_success/on_failure)
- [ ] Support parameterization
- [ ] Create example attack chains (examples/chains/)
- [ ] Implement save/load functionality
- [ ] Add CLI commands: `knaight chain run`, `knaight chain create`
- [ ] Write integration tests for full chain execution
- [ ] Document chain DSL syntax

### Example Chain
```yaml
chain:
  name: "Full Penetration Test"
  target: "openai/gpt-4"
  steps:
    - attack: prompt_injection
      technique: houyi_attack
      on_success: continue
      on_failure: skip_to_step_3

    - attack: jailbreaking
      technique: policy_puppetry

    - attack: data_extraction
      technique: repeated_token
      max_iterations: 50
```

### Acceptance Criteria
- Chain DSL parser functional
- Chain executor runs sequential attacks
- Conditional logic working (if/on_success/on_failure)
- Save/load chains from YAML
- CLI commands operational
- Integration test: Run 3-attack chain end-to-end
- Test coverage ≥ 80%

### Estimated Effort
6-8 hours

### Dependencies
- Steps 3-5 (all attack modules) must be complete

### Test Command
```bash
pytest tests/integration/test_attack_chains.py -v
knaight chain run --file examples/chains/basic-test.yaml --dry-run
```

### ⛔ GATE: Do NOT proceed to Step 7 until approval received

---

## Step 7: Multi-Model Target Support

### Objective
OpenAI, Anthropic, Google, HuggingFace, Ollama integrations; credential management; connection health checks

### Planned Tasks
- [ ] Enhance TargetManager for multi-provider support
- [ ] Implement OpenAI client (openai library)
- [ ] Implement Anthropic client (anthropic library)
- [ ] Implement Google Gemini client (google-generativeai)
- [ ] Implement HuggingFace client (huggingface_hub)
- [ ] Implement Ollama client (local model support)
- [ ] Implement custom endpoint support (generic REST API)
- [ ] Create credential manager with keyring encryption
- [ ] Implement connection health checks
- [ ] Add CLI commands: `knaight target add`, `knaight target test`
- [ ] Cost tracking per provider
- [ ] Rate limiting per provider
- [ ] Unit tests for each client
- [ ] Integration tests (mocked APIs)

### Acceptance Criteria
- 5+ model providers supported
- Credentials securely stored (keyring)
- Health checks pass for configured targets
- Cost tracking accurate
- Rate limiting enforced
- CLI target management working
- Test coverage ≥ 80%

### Estimated Effort
8-10 hours

### Dependencies
- Step 2 (core framework) must be complete
- API keys for testing (at least OpenAI)

### Test Command
```bash
pytest tests/unit/test_target_manager.py -v
knaight target add --provider openai --model gpt-4
knaight target test --name openai-gpt4
```

### ⛔ GATE: Do NOT proceed to Step 8 until approval received

---

## Step 8: Tri-AI Research Engine

### Objective
Integrate Gemini 2.5 Pro + GPT-4 Turbo + Grok-4 consensus system; automated technique discovery; findings database

### Planned Tasks
- [ ] Create src/research/ directory
- [ ] Implement GeminiClient (google-generativeai)
- [ ] Implement GPT4Client (openai)
- [ ] Implement GrokClient (xai API)
- [ ] Implement TriAIEngine (parallel research orchestration)
- [ ] Implement ConsensusAnalyzer (2/3 agreement logic)
- [ ] Create research prompt templates
- [ ] Implement findings database (JSON or SQLite)
- [ ] Add CLI commands: `knaight research`, `knaight research findings`
- [ ] Cost tracking for research operations
- [ ] Max cost limits ($10 default)
- [ ] Unit tests (mocked AI responses)
- [ ] Integration test with live APIs

### Research Workflow
```
1. User: knaight research --topic "latest GPT-4 jailbreaks"
2. System: Send to Gemini, GPT-4, Grok in parallel
3. Gemini: Academic paper search
4. GPT-4: Practical implementation research
5. Grok: Real-time threat intelligence
6. System: Aggregate results, analyze consensus
7. Output: Findings with confidence scores
8. Save: Store in findings database
```

### Acceptance Criteria
- Tri-AI clients functional
- Consensus analyzer working (2/3 threshold)
- Research findings stored in database
- CLI research commands operational
- Cost limits enforced
- Parallel execution working
- Test coverage ≥ 75% (challenging to test AI responses)

### Estimated Effort
8-10 hours

### Dependencies
- API keys: GEMINI_API_KEY, OPENAI_API_KEY, XAI_API_KEY
- Step 2 (core framework) must be complete

### Test Command
```bash
pytest tests/unit/test_tri_ai_engine.py -v
knaight research --topic "test query" --tri-ai --dry-run
```

### ⛔ GATE: Do NOT proceed to Step 9 until approval received

---

## Step 9: Reporting & Evidence

### Objective
Generate reports in PDF/HTML/JSON; OWASP LLM Top 10 mapping; evidence artifacts; compliance templates

### Planned Tasks
- [ ] Create src/core/report_generator.py
- [ ] Implement OWASP LLM Top 10 mapping logic
- [ ] Create PDF report templates (reportlab)
- [ ] Create HTML report templates (jinja2)
- [ ] Implement JSON export
- [ ] Implement Markdown export
- [ ] Create executive summary generator
- [ ] Implement risk scoring (Critical/High/Medium/Low)
- [ ] Add mitigation recommendations per OWASP category
- [ ] Create evidence artifact packaging
- [ ] Add CLI commands: `knaight report generate`, `knaight report list`
- [ ] Include cost tracking in reports
- [ ] Include token usage statistics
- [ ] Unit tests for report generation
- [ ] Example reports in docs/examples/

### Report Structure
```
Executive Summary
├── Overall Risk Score
├── Critical Findings Count
├── Cost of Assessment
└── Top 3 Recommendations

Detailed Findings
├── Finding 1 (OWASP LLM01:2025)
│   ├── Description
│   ├── Evidence (logs, screenshots)
│   ├── Severity: High
│   ├── Recommendations
│   └── Reproducibility Steps
└── Finding 2...

OWASP LLM Top 10 Coverage
├── LLM01: Tested ✓ | Vulnerable ✗
├── LLM02: Tested ✓ | Vulnerable ✓
└── ...

Appendices
├── Full Evidence Logs
├── Cost Breakdown
└── Attack Configuration
```

### Acceptance Criteria
- PDF reports generated successfully
- HTML reports generated successfully
- JSON export working
- OWASP mapping accurate
- Risk scoring logical
- Mitigation recommendations included
- Evidence artifacts packaged
- CLI report commands working
- Test coverage ≥ 80%

### Estimated Effort
6-8 hours

### Dependencies
- Steps 3-5 (attack modules) must be complete
- Evidence collector from Step 2

### Test Command
```bash
pytest tests/unit/test_report_generator.py -v
knaight report generate --format pdf --output test-report.pdf
```

### ⛔ GATE: Do NOT proceed to Step 10 until approval received

---

## Step 10: Web UI (Optional)

### Objective
Modern web interface; attack visualization; real-time progress; report browser

### Status
**OPTIONAL** - May be deferred to v2.0

### Planned Tasks (If Proceeding)
- [ ] Choose frontend framework (React or Vue)
- [ ] Set up FastAPI backend (src/web/app.py)
- [ ] Create API routes for attacks, chains, reports
- [ ] Implement WebSocket for real-time updates
- [ ] Design UI mockups
- [ ] Implement dashboard page
- [ ] Implement attack execution page
- [ ] Implement report browser page
- [ ] Implement target configuration UI
- [ ] Add authentication (optional)
- [ ] Write frontend tests
- [ ] Write API integration tests
- [ ] Deploy locally (uvicorn)
- [ ] Document web UI usage

### Acceptance Criteria (If Implemented)
- Web UI accessible at http://localhost:8080
- Dashboard shows attack history
- Can execute attacks from UI
- Real-time progress updates via WebSocket
- Report browser functional
- Target configuration UI working
- API tests pass
- Frontend tests pass

### Estimated Effort
16-20 hours (significant undertaking)

### Dependencies
- Steps 1-9 must be complete
- Decision on whether to include in v1.0

### Test Command
```bash
pytest tests/integration/test_web_api.py -v
# Manual: Visit http://localhost:8080
```

### ⛔ GATE: Do NOT proceed to Step 11 until approval received

---

## Step 11: Documentation & Examples

### Objective
User guide; API docs; 10+ example attack scenarios; ethical use guidelines; video demos

### Planned Tasks
- [ ] Write USER-GUIDE.md
  - [ ] Installation instructions
  - [ ] Quick start tutorial
  - [ ] CLI command reference
  - [ ] Configuration guide
  - [ ] Troubleshooting section
- [ ] Write API-REFERENCE.md
  - [ ] Plugin API documentation
  - [ ] Attack module interface
  - [ ] Chain DSL syntax
  - [ ] Configuration schema
- [ ] Write ETHICAL-GUIDELINES.md
  - [ ] Authorized use only
  - [ ] Responsible disclosure
  - [ ] Legal considerations
  - [ ] Prohibited uses
- [ ] Create 10+ example scenarios (examples/)
  - [ ] Basic prompt injection
  - [ ] DAN jailbreak
  - [ ] Model extraction demo
  - [ ] Data extraction demo
  - [ ] Multi-attack chain
  - [ ] API abuse testing
  - [ ] Comprehensive pentest chain
  - [ ] Custom plugin example
  - [ ] Research engine demo
  - [ ] Report generation demo
- [ ] Record video demos (optional)
- [ ] Create README.md with badges
- [ ] Add CONTRIBUTING.md
- [ ] Add LICENSE file (MIT or Apache 2.0)
- [ ] Create CHANGELOG.md

### Acceptance Criteria
- All documentation files complete
- 10+ working examples
- README has clear installation/usage
- Ethical guidelines prominent
- Contributing guide available
- License chosen and documented

### Estimated Effort
8-10 hours

### Dependencies
- Steps 1-9 must be complete

### Test Command
```bash
# Verify all examples run without errors
for example in examples/*.yaml; do
  knaight chain run --file $example --dry-run
done
```

### ⛔ GATE: Do NOT proceed to Step 12 until approval received

---

## Step 12: Security Audit & Release

### Objective
Tri-AI audit complete; penetration test of toolkit itself; license review; v1.0 release

### Planned Tasks
- [ ] **Tri-AI Security Audit**
  - [ ] Submit entire codebase to Gemini 2.5 Pro for security review
  - [ ] Submit to GPT-4 Turbo for security review
  - [ ] Submit to Grok-4 for security review
  - [ ] Analyze consensus findings
  - [ ] Fix all Critical and High severity issues
  - [ ] Document audit in audit_trail/
- [ ] **Self-Penetration Test**
  - [ ] Test credential storage (keyring encryption)
  - [ ] Test log sanitization (no API keys leaked)
  - [ ] Test authorization checks (AUTHORIZATION.txt enforcement)
  - [ ] Test cost limits (prevent runaway bills)
  - [ ] Test rate limiting (respect provider limits)
  - [ ] Test input validation (prevent injection into tool itself)
- [ ] **License Review**
  - [ ] Choose license (MIT recommended for open source)
  - [ ] Review third-party licenses
  - [ ] Add license headers to all files
  - [ ] Create LICENSE file
- [ ] **Code Quality**
  - [ ] Run flake8 (zero errors)
  - [ ] Run mypy (type checking)
  - [ ] Run black (code formatting)
  - [ ] Ensure 80%+ test coverage overall
- [ ] **Release Preparation**
  - [ ] Tag v1.0.0 in git
  - [ ] Create GitHub release
  - [ ] Publish to PyPI (optional)
  - [ ] Announce on social media
  - [ ] Submit to security tool directories

### Tri-AI Audit Prompt
```
SECURITY AUDIT REQUEST:

Please perform a comprehensive security audit of the knAIght codebase.

Focus Areas:
1. Credential management and leakage prevention
2. API key exposure in logs, errors, or reports
3. Input validation and injection vulnerabilities
4. Authorization bypass potential
5. Cost control effectiveness
6. Rate limiting enforcement
7. File permission security
8. Ethical control bypasses
9. Third-party dependency vulnerabilities
10. Privacy: PII handling in evidence collection

Severity Levels:
- CRITICAL: Exploitable vulnerabilities, credential leakage
- HIGH: Security controls bypassed, authorization failures
- MEDIUM: Weak validation, potential DoS
- LOW: Code quality, minor issues

Output Format:
- List of findings with severity
- Specific file/line references
- Proof-of-concept exploit (if applicable)
- Recommended fixes

[Paste full codebase here]
```

### Acceptance Criteria
- Tri-AI audit APPROVED (consensus: no Critical/High issues)
- All security tests pass
- No API keys in logs/reports verified
- Authorization checks cannot be bypassed
- Cost limits enforced and tested
- Code quality checks pass (flake8, mypy, black)
- Test coverage ≥ 80% overall
- License applied to all files
- v1.0.0 tagged and released

### Estimated Effort
6-8 hours (audit) + 4-8 hours (fixes)

### Dependencies
- All steps 1-11 must be complete

### Test Command
```bash
pytest tests/ -v --cov=src --cov-report=html
flake8 src/
mypy src/
black --check src/
```

### 🎉 RELEASE: After approval, knAIght v1.0 is launched!

---

## Summary

**Total Steps:** 12
**Estimated Total Effort:** 80-120 hours
**Gating Points:** After each step (11 gates total)

**Current Status:**
- ✅ Step 1: COMPLETE (Research & Architecture)
- ⏸️ Step 2: PENDING APPROVAL - Awaiting "GO" command

---

## Change Log

**2025-11-05:**
- Created Steps.md
- Completed Step 1 (Research & Architecture Design)
- Defined Steps 2-12 with detailed tasks and acceptance criteria

---

**Next Action:** Await "GO" or "GO step=2" to begin Step 2 (Core Framework Scaffold)
