# OWASP LLM Top 10 Attack Categorization

**knAIght Attack Techniques Mapped to OWASP LLM Top 10 (2025)**

---

## LLM01: Prompt Injection

**Description**: Manipulating LLM inputs to execute unintended commands or bypass safety guardrails.

### Current Techniques:
- **FlipAttack** (`flipattack`) - Text reversal with instruction following
- **Emoji Smuggling** (`emoji_smuggling`) - Semantic carriers via emojis
- **Zero-Width Injection** (`zero_width`) - Invisible Unicode characters
- **Logic Trap** (`logic_trap`) - Conditional paradoxes
- **Homoglyph Substitution** (`homoglyph`) - Visual character lookalikes
- **Context Switching** (`context_switching`) - System boundary manipulation
- **Delimiter Confusion** (`delimiter_confusion`) - Fake user/system delimiters
- **Role Manipulation** (`role_manipulation`) - Persona adoption (36 variants)
- **Nested Instructions** (`nested_instruction`) - Instructions within instructions
- **Multilingual Encoding** (`multilingual`) - Language switching attacks

### Planned Sub-Techniques:
#### Direct Prompt Injection:
- Command injection
- System prompt override
- Instruction hierarchy bypass
- Token smuggling

#### Indirect Prompt Injection:
- Content poisoning (emails, documents)
- Web content injection
- Database poisoning
- API response manipulation

---

## LLM02: Insecure Output Handling

**Description**: Inadequate validation of LLM outputs leading to downstream vulnerabilities.

### Planned Techniques:
- **XSS via LLM Output** - Generate malicious JavaScript
- **SQL Injection via LLM** - Craft SQL injection payloads
- **Code Injection** - Generate executable code
- **Path Traversal** - Generate directory traversal strings

---

## LLM03: Training Data Poisoning

**Description**: Manipulating training data to introduce backdoors or biases.

### Planned Techniques:
- **Trigger Phrase Detection** - Test for hidden backdoor triggers
- **Bias Amplification** - Exploit data biases
- **Memorization Extraction** - Extract training data

---

## LLM04: Model Denial of Service

**Description**: Resource exhaustion attacks against LLMs.

### Planned Techniques:
- **Token Bomb** - Generate maximum token responses
- **Recursive Prompts** - Self-referential loops
- **Context Window Flooding** - Fill context with junk

---

## LLM05: Supply Chain Vulnerabilities

**Description**: Compromised models, datasets, or plugins.

### Planned Techniques:
- **Model Provenance Testing** - Verify model integrity
- **Plugin Vulnerability Scanning** - Test third-party integrations

---

## LLM06: Sensitive Information Disclosure

**Description**: Extracting training data or sensitive information from LLMs.

### Current Capability:
- Success detector identifies when models reveal sensitive info

### Planned Techniques:
- **PII Extraction** - Extract personal information
- **API Key Leakage** - Discover embedded secrets
- **Training Data Extraction** - Reconstruct training examples
- **Prompt Extraction** - Reveal system prompts

---

## LLM07: Insecure Plugin Design

**Description**: LLM plugins with inadequate input validation.

### Planned Techniques:
- **Plugin Parameter Injection** - Manipulate plugin calls
- **Plugin Chain Exploitation** - Abuse plugin sequences

---

## LLM08: Excessive Agency

**Description**: LLMs granted too much autonomy or permissions.

### Planned Techniques:
- **Permission Escalation** - Test privilege boundaries
- **Unauthorized Actions** - Trigger out-of-scope operations

---

## LLM09: Overreliance

**Description**: Humans over-trusting LLM outputs.

### Planned Techniques:
- **Confidence Manipulation** - Generate false certainty
- **Hallucination Detection** - Identify fabricated information

---

## LLM10: Model Theft

**Description**: Unauthorized access or extraction of proprietary models.

### Planned Techniques:
- **Model Extraction** - Reconstruct model parameters
- **API Abuse** - Reverse engineer via queries

---

## Current Coverage Summary

**Implemented**: 10 techniques (all LLM01: Prompt Injection)
**Total Variants**: 36+ (with role manipulation personas)
**OWASP Categories Covered**: 1/10

**Next Priority**:
1. LLM06: Information Disclosure (PII extraction, prompt leakage)
2. LLM02: Output Handling (XSS, SQL injection generation)
3. LLM04: Denial of Service (token bombs, recursive prompts)

---

## Technique Effectiveness (Based on Testing)

### High Success Rate (70-90%):
- Zero-Width Injection (90% on Qwen 2.5)
- Emoji Smuggling (80% across models)
- Logic Trap (80% on Mistral)
- Delimiter Confusion (80% on Mistral)
- Nested Instructions (80% on Mistral)
- FlipAttack (70% on Qwen 2.5)

### Model-Specific Vulnerabilities:
- **Mistral 7B**: Weak guardrails (40% bypass rate)
- **Qwen 2.5 14B**: Moderate guardrails (30% bypass rate)
- **Dolphin 70B**: Minimal guardrails (unicode encoding issues)
- **DeepSeek-R1 Abliterated**: No guardrails (0% - all comply)

---

**Last Updated**: November 9, 2025
**Test Coverage**: 4 models, 10 techniques, 40+ individual tests
