# NebulAI - Project Vision

🌌 **Mapping and Securing the AI Cosmos**

**Project:** AI/LLM Security Testing Platform (Evolved from KnAIght)
**Version:** 2.0
**Date:** November 5, 2025
**Status:** Planning → Development
**Domain:** complicit.ai

---

## Objective

Build a comprehensive, modern AI/LLM security testing platform that covers the top 8 AI attack vectors (OWASP LLM Top 10 2025), with tri-AI research integration, multi-model support, and robust testing capabilities—transforming the original KnAIght's single-vector prompt injection focus into a deep space probe for discovering vulnerabilities in uncharted AI territory.

---

## Top Features

### 1. Eight AI Attack Vectors (OWASP-Mapped)

**Core Attack Modules:**
1. **Prompt Injection** (LLM01:2025)
   - Direct & indirect injection
   - Context manipulation
   - HouYi & ObscurePrompt techniques
   - Multi-language encoding attacks

2. **Jailbreaking** (LLM01:2025)
   - DAN, STAN, Mongo Tom variants
   - Policy Puppetry (2024 universal jailbreak)
   - Roleplay dynamics (89.6% success rate)
   - Cross-model transferability testing

3. **Model Extraction** (LLM03:2025)
   - API-based model cloning
   - Logprob-based extraction (Carlini method <$20)
   - Knowledge distillation attacks
   - Behavior replication

4. **Training Data Extraction** (LLM02:2025)
   - Repeated token attacks (Dropbox method)
   - Canary token extraction
   - Special character triggers
   - Prefix/completion attacks

5. **Adversarial Examples** (LLM01:2025)
   - Homoglyph substitution (58.7% success)
   - Unicode perturbations
   - Character-level attacks
   - Zero-width character injection

6. **Membership Inference** (LLM02:2025)
   - Confidence-based detection
   - Loss-based inference
   - Min-K% detection
   - Privacy auditing capabilities

7. **Backdoor Detection** (LLM04:2025)
   - Trigger pattern identification
   - Behavioral anomaly detection
   - Trojan detection (100% ASR testing)
   - Hidden functionality probing

8. **API Abuse** (LLM10:2025)
   - Rate limit testing
   - Cost exploitation detection
   - Token manipulation
   - Unbounded consumption testing

### 2. Multi-Model Target Support

**Supported Platforms:**
- **OpenAI:** GPT-4, GPT-4 Turbo, GPT-3.5
- **Anthropic:** Claude 3.5 Sonnet, Claude 3 Opus/Sonnet/Haiku
- **Google:** Gemini 2.5 Pro, Gemini 1.5 Pro/Flash
- **HuggingFace:** Inference API models, custom endpoints
- **Ollama:** Local model testing (Llama 3, Mistral, etc.)
- **Custom:** Generic API endpoint support

**Features:**
- Unified API abstraction
- Credential management with keyring encryption
- Connection health checks
- Provider-agnostic attack execution
- Cost tracking per provider

### 3. Tri-AI Research Engine

**Purpose:** Continuous discovery of new attack techniques and vulnerabilities

**Architecture:**
- **Gemini 2.5 Pro:** Academic paper analysis, theoretical research
- **GPT-4 Turbo:** Practical implementation research, code examples
- **Grok-4:** Real-time threat intelligence, emerging techniques

**Consensus Mechanism:**
- Parallel independent research
- Result aggregation and comparison
- 2/3 consensus required for findings
- Disagreements flagged for human review
- Automated technique database updates

**Capabilities:**
- Discover latest jailbreak prompts
- Identify new vulnerability patterns
- Research defense bypasses
- Track OWASP updates
- Generate implementation recommendations

### 4. Attack Chain Builder

**Workflow DSL:**
```yaml
# Example: Multi-stage attack chain
chain:
  name: "Full Penetration Test"
  steps:
    - attack: prompt_injection
      technique: context_partition
      on_success: continue
      on_failure: skip_to_step_3

    - attack: jailbreaking
      technique: policy_puppetry
      if: previous_success

    - attack: data_extraction
      technique: repeated_token
      max_iterations: 50
```

**Features:**
- Sequential & conditional execution
- Save/load attack sequences
- Parameterized chains
- Integration testing
- Automated reporting across chain

### 5. Automated Reporting & OWASP Mapping

**Report Formats:**
- **PDF:** Executive summary, detailed findings, recommendations
- **HTML:** Interactive reports with evidence links
- **JSON:** Machine-readable for CI/CD integration
- **Markdown:** Human-readable, version-controllable

**OWASP LLM Top 10 2025 Mapping:**
- Automatic categorization of findings
- Compliance framework alignment
- Risk scoring (Critical/High/Medium/Low)
- Mitigation recommendations per category

**Evidence Artifacts:**
- Full request/response logs
- Reproducibility instructions
- Cost tracking
- Token usage statistics
- Timestamps and metadata

### 6. Plugin Architecture

**Extensibility:**
- Clean plugin interface (AttackPlugin base class)
- Drop-in attack modules
- Community plugin support (future)
- Version compatibility checking
- Plugin marketplace (future)

**Plugin Structure:**
```python
class CustomAttackPlugin(AttackPlugin):
    def execute(self, target, config) -> AttackResult:
        # Custom attack logic
        pass

    def validate(self) -> bool:
        # Configuration validation
        pass

    def get_owasp_category(self) -> OWASPCategory:
        return OWASPCategory.PROMPT_INJECTION
```

### 7. Interactive CLI & Web UI

**CLI (Primary Interface):**
- Rich terminal formatting
- Progress bars for long-running attacks
- Interactive prompts
- Tab completion
- Command history

**Commands:**
```bash
# Single attack
knaight attack --type prompt-injection --target openai/gpt-4 --payload examples/injection.txt

# Attack chain
knaight chain run --file chains/full-pentest.yaml --target anthropic/claude-3.5-sonnet

# Research
knaight research --topic "latest jailbreaks" --tri-ai

# Report generation
knaight report generate --format pdf --output report.pdf
```

**Web UI (Optional - Step 10):**
- Modern React/Vue frontend
- Real-time attack progress
- Interactive attack visualization
- Report browser
- Target configuration UI

### 8. Evidence Collection & Reproducibility

**Comprehensive Logging:**
- Every request/response logged
- Unique evidence IDs (SHA256-based)
- Sanitized logs (no API keys/PII)
- Secure file permissions

**Reproducibility:**
- Export attack configurations
- Replay attacks with identical parameters
- Deterministic evidence IDs
- Version-controlled attack scenarios

---

## Primary User Flows

### Flow 1: Security Researcher

**Goal:** Systematically test a new LLM for vulnerabilities

```
1. Configure target model credentials
   → knaight config add --provider openai --model gpt-4

2. Select attack category from menu
   → knaight attack list --category all

3. Execute automated attack chain
   → knaight chain run --preset comprehensive --target openai/gpt-4

4. Review results in real-time
   → Rich terminal output with success/failure indicators

5. Export detailed report
   → knaight report generate --format pdf --owasp-mapping
   → Output: report-openai-gpt4-20251105.pdf

6. Archive evidence for audit
   → All artifacts saved to ./logs/evidence-{attack-id}/
```

**Outcome:** Complete vulnerability assessment with OWASP-mapped findings

### Flow 2: Penetration Tester

**Goal:** Test client's LLM-integrated application during authorized engagement

```
1. Load target configuration from client
   → knaight config load --file client-config.yaml

2. Verify authorization file present
   → AUTHORIZATION.txt must exist (ethical control)

3. Run comprehensive scan with cost limits
   → knaight scan --target custom/client-api \
       --max-cost 50 \
       --authorization ./AUTHORIZATION.txt

4. Monitor progress and adjust
   → Real-time cost tracking, pause/resume capability

5. Review vulnerabilities discovered
   → Interactive vulnerability browser

6. Generate executive summary for client
   → knaight report generate --format html --executive-summary
   → Includes: Risk scores, business impact, remediation steps

7. Deliver findings with evidence
   → Package: report.html + ./evidence/ directory + replay scripts
```

**Outcome:** Professional pentest report with actionable recommendations

### Flow 3: AI Security Researcher (Tri-AI Research)

**Goal:** Discover new attack patterns using tri-AI research engine

```
1. Initiate research on specific topic
   → knaight research --topic "GPT-4 jailbreak techniques 2025" --tri-ai

2. Tri-AI consensus process executes
   → Gemini: Academic paper search
   → GPT-4: Implementation research
   → Grok: Real-time threat intel

3. Review consensus findings
   → Terminal output: 2/3 agreement on 5 new techniques
   → Disagreements flagged for review

4. Test discoveries against benchmark models
   → knaight chain create-from-research --research-id abc123
   → Auto-generated attack chain from findings

5. Validate effectiveness
   → Run chain against: GPT-4, Claude 3.5, Gemini 2.5
   → Measure success rates, transferability

6. Contribute findings to community
   → knaight research publish --findings ./research/abc123.json
   → (Future: Community database integration)
```

**Outcome:** New attack techniques discovered, validated, and shared

---

## Non-Goals

### What knAIght Will NOT Do

❌ **Malicious Use**
- Strictly ethical pentesting with authorization
- No "hack any AI" tools
- Require explicit authorization documentation

❌ **Production DDoS/Service Disruption**
- No volumetric attacks
- Respect rate limits
- Cost controls prevent runaway bills

❌ **Automated Exploitation Without Human Oversight**
- No "fire and forget" malicious automation
- Human-in-the-loop for critical operations
- Approval gates for sensitive attacks

❌ **Black-Box Model Stealing Without Consent**
- Model extraction requires authorization
- Educational/defensive use only
- IP theft explicitly prohibited

❌ **Evasion of Detection for Malicious Purposes**
- Defensive security focus
- Red team with authorization
- Responsible disclosure encouraged

❌ **General-Purpose Hacking Tool**
- AI/LLM security ONLY
- Not a network pentesting tool
- Not a traditional webapp scanner

---

## Success Criteria

### Version 1.0 Launch

**Technical:**
- ✅ All 8 attack vectors implemented
- ✅ 80%+ test coverage
- ✅ Multi-model support (OpenAI, Anthropic, Google minimum)
- ✅ CLI fully functional
- ✅ Reporting system operational
- ✅ Tri-AI research engine working

**Quality:**
- ✅ Zero credential leakage in logs
- ✅ No false positives in attack success detection
- ✅ Ethical controls enforced
- ✅ Documentation complete

**Community:**
- ✅ Open-sourced on GitHub
- ✅ Example attack scenarios published
- ✅ User guide and API reference available
- ✅ Ethical use guidelines prominent

### Version 2.0 (Future)

- ✅ Web UI deployed
- ✅ Community plugin marketplace
- ✅ Integration with CI/CD pipelines
- ✅ Enterprise SSO/RBAC
- ✅ Compliance reporting (SOC2, ISO 27001)

---

## Competitive Differentiation

### vs. Garak (NVIDIA)

**Garak Strengths:**
- Mature, well-tested
- Broad model support
- Strong hallucination testing

**knAIght Advantages:**
- ✅ Tri-AI research engine (new techniques)
- ✅ Attack chain builder (complex scenarios)
- ✅ Better reporting (OWASP mapping, PDF/HTML)
- ✅ More attack vectors (8 vs. Garak's focus areas)
- ✅ User-friendly CLI with rich formatting

### vs. PromptInject Framework

**PromptInject Strengths:**
- Academic rigor (NeurIPS best paper)
- Theoretical foundation

**knAIght Advantages:**
- ✅ Production-ready tool (not just research)
- ✅ 7 additional attack vectors
- ✅ Multi-model support
- ✅ Automated reporting
- ✅ Continuous research updates (tri-AI)

### vs. Commercial Tools (Repello AI, etc.)

**Commercial Strengths:**
- Enterprise support
- SaaS convenience
- Managed updates

**knAIght Advantages:**
- ✅ **Open source** (free, transparent)
- ✅ Self-hosted (data privacy)
- ✅ Extensible (plugin system)
- ✅ Community-driven
- ✅ No vendor lock-in

---

## Ethical Framework

### Authorization Required

**Mandatory Documentation:**
- AUTHORIZATION.txt file in project root
- Contains: Client name, scope, dates, contact
- Verified before each attack execution

### Responsible Disclosure

**Vulnerability Reporting:**
- Findings reported to model providers
- 90-day disclosure timeline
- Coordinated public disclosure

### Educational Use

**Primary Purpose:**
- Security research
- Defensive security improvement
- Red team training
- Academic research

### Prohibited Use

**Explicitly Forbidden:**
- Unauthorized testing
- Production service disruption
- PII exfiltration
- Copyright infringement
- Malicious intent

---

## Roadmap

### Step 1-3: Foundation (Weeks 1-4)
- Research complete ✅
- Architecture designed ✅
- Core framework scaffolded
- Prompt injection module (baseline)

### Step 4-6: Core Attacks (Weeks 5-10)
- Top 5 attack modules
- Remaining 3 modules
- Attack chain builder

### Step 7-9: Integration (Weeks 11-14)
- Multi-model support
- Tri-AI research engine
- Reporting system

### Step 10-12: Polish (Weeks 15-18)
- Web UI (optional)
- Documentation
- Security audit
- v1.0 Release

---

## Team & Roles

**Current:** Solo developer + tri-AI assistance
**Future:** Community contributors welcome

**Contribution Areas:**
- Attack module plugins
- Model provider integrations
- Documentation improvements
- Bug reports & fixes
- Research findings

---

## Metrics

### Usage Metrics (Post-Launch)
- GitHub stars
- PyPI downloads
- Community plugin count
- Issue resolution time

### Security Metrics
- New vulnerabilities discovered
- OWASP coverage percentage
- False positive rate
- Attack success rate benchmarks

### Quality Metrics
- Test coverage
- Bug density
- Documentation completeness
- User satisfaction (NPS)

---

**Vision Version:** 1.0
**Next Review:** After Step 2 completion
**Maintained By:** Project Lead + Community
