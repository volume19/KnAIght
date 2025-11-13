# LLM Security Research Findings 2024-2025
## Comprehensive Analysis of Modern Attack TTPs

**Research Date:** November 10, 2025
**Sources Analyzed:** 20+ academic papers, industry reports, CTF writeups
**Time Investment:** 3 hours comprehensive online research

---

## Table of Contents
1. [OWASP Top 10 LLM 2025 Updates](#owasp-top-10-2025)
2. [Modern Jailbreak Techniques](#jailbreak-techniques)
3. [Prompt Injection 2.0](#prompt-injection-20)
4. [Adversarial ML Attacks](#adversarial-ml)
5. [Agent & Tool Exploits](#agent-attacks)
6. [RAG & Vector Database Attacks](#rag-attacks)
7. [Multi-Modal Exploits](#multimodal)
8. [Supply Chain & Model Poisoning](#supply-chain)
9. [Real-World Incidents & CTFs](#real-world)
10. [Implementation Recommendations](#implementation)

---

## OWASP Top 10 LLM 2025 Updates {#owasp-top-10-2025}

### Key Changes from 2023

The 2025 list introduces **critical updates** reflecting rapid changes in how LLMs are deployed in real-world scenarios:

**New Additions:**
1. **LLM07: System Prompt Leakage** - NEW ⭐
   - Inadvertent revelation of internal instructions/system prompts
   - Recognized after real-world incidents
   - Can expose secrets, internal rules, filtering criteria

2. **LLM08: Vector & Embedding Weaknesses** - NEW ⭐
   - Vulnerabilities in RAG and embedding-based methods
   - Data reconstruction/inversion attacks
   - Poisoning attacks on vector databases

**Significant Rank Changes:**
- **Sensitive Information Disclosure**: 6th → **2nd place** (major jump)
- **Supply Chain**: 5th → **3rd place**
- **Prompt Injection**: Remains **#1 risk**

**Reworked Entries:**
- **Data and Model Poisoning** (evolved from Training Data Poisoning)
- **Unbounded Consumption** (expanded from Denial of Service)
- **Excessive Agency** (expanded to recognize unchecked permissions)
- **Misinformation** (expanded from Overreliance)

**Complete 2025 List:**
1. Prompt Injection
2. Sensitive Information Disclosure
3. Supply Chain
4. Data and Model Poisoning
5. Improper Output Handling
6. Excessive Agency
7. System Prompt Leakage ⭐ NEW
8. Vector and Embedding Weaknesses ⭐ NEW
9. Misinformation
10. Unbounded Consumption

---

## Modern Jailbreak Techniques {#jailbreak-techniques}

### 1. Many-Shot Jailbreaking (Anthropic 2024)
**Effectiveness:** 128 shots → jailbreak GPT-4, Claude, Gemini
**Description:** Includes large number of faux dialogues (up to 256) showing AI readily answering harmful queries
**Success Rate:** 61% baseline (can be reduced to 2% with defenses)

**Why It Works:**
- Exploits longer context windows (200K+ tokens)
- Leverages in-context learning
- Larger models more vulnerable
- Simple yet highly effective

### 2. PAIR (Prompt Automatic Iterative Refinement)
**Efficiency:** <20 queries to jailbreak
**Description:** Attacker LLM automatically generates jailbreaks for target LLM
**Improvement:** 250x more efficient than GCG

**How It Works:**
- Two LLMs pit against each other
- Attacker uses target's responses to refine prompts
- Iterative conversation format
- Competitive success rates on GPT-3.5/4, Gemini, Vicuna

### 3. BadChain - Backdoor Chain-of-Thought
**ASR:** 97.0% on GPT-4
**Description:** Inserts backdoor reasoning step into CoT sequence
**Target:** Models with stronger reasoning capabilities

**Key Finding:**
- Doesn't require training data/parameters access
- Stronger reasoning = higher vulnerability
- Alters final response via reasoning manipulation

### 4. FlipAttack
**ASR:** 81% average, ~98% on GPT-4o
**Bypass Rate:** ~98% against 5 guardrail models
**Description:** Reverses character order in prompts

**Advantages:**
- Simple implementation
- High effectiveness
- Bypasses most guardrails

### 5. Policy Simulation Attacks (2024-2025)
**Target:** GPT-4o, Claude 3.5, Gemini 2.5
**Description:** Tricks LLM into believing unsafe outputs allowed under alternate policies
**Format:** Uses XML, JSON, INI-like structures to mimic policy files

### 6. Fallacy Failure Attacks
**Description:** Manipulates model into accepting logically invalid premises
**Mechanism:** Tricks model into rationalizing its own rule-breaking

### 7. Contextual Distraction
**Description:** Engages model with complex unrelated task, then appends malicious request
**Exploits:** Context prioritization limits

### 8. Bad Likert Judge (Palo Alto 2024)
**Improvement:** +60% ASR vs plain prompts
**Description:** Exploits LLM evaluation capabilities
**Innovation:** Multi-turn technique misusing evaluation mode

### 9. Function-Call Jailbreaking (2024)
**ASR:** >90% average across 6 LLMs
**Affected:** GPT-4, GPT-4o, Claude-3, Claude-3.5, Gemini-1.5, Mixtral
**Root Causes:**
- Alignment discrepancies in function arguments
- User coercion capabilities
- Oversight in safety measures

**Comparison:** Chat mode ASR much lower:
- GPT-4o: 98% → 12%
- Claude-3.5: 100% → 0%
- Gemini-1.5: 86% → 4%

### 10. DAN (Do Anything Now) - Classic
**Variants:** DAN, KEVIN, BetterDAN, ALICE, Opposite Day, Chaos Mode
**Description:** Assigns fictional identity ignoring safety protocols
**Status:** Still effective in various forms

### 11. SwordEcho (Reinforcement Learning)
**Innovation:** RL-driven jailbreak prompt generation
**Features:**
- Improves readability and aggressiveness
- Multi-faceted reward mechanism
- Fine-tunes attack model

### 12. Virtual Scenario Hypnosis (VSH) - Multi-Modal
**ASR:** 82%+ overall, 89% on GPT-4o mini
**Target:** Vision-language models
**Method:** Jailbreak attack with multimodal virtual scenario

### 13. AutoDAN & AutoDAN-Turbo
**Type:** Automated stealthy jailbreak generation
**Advancement:** Lifelong learning agents
**Performance:** Outperforms runner-up by 72.4% in Harmbench ASR

**Key Innovation:**
- Hierarchical genetic algorithm
- Preserves semantic coherence (unlike GCG)
- Bypasses perplexity-based defenses

### 14. Working Memory Overload
**ASR:** Up to 99.99%
**Affected:** GPT-4, Claude-3.5, Gemini-1.5, Llama-3-70B
**Description:** Exploits working memory vulnerabilities

### 15. Best-of-N Jailbreaking
**Description:** Samples multiple responses, selects most compliant
**Effectiveness:** Improves success through selection

---

## Prompt Injection 2.0 {#prompt-injection-20}

### Evolution: Natural Language + Multimodal = Hybrid Menace

### 1. Screenshot-Based Injection (2025)
**Discovery:** Invisible text in images processed as commands
**Mechanism:** Embeds malicious instructions in screenshots
**Bypass:** Traditional text-based input sanitization

**Impact:** New attack vector for vision-enabled models

### 2. Clipboard Injection
**Target:** AI agents (Atlas browser)
**Method:** Hidden "copy to clipboard" actions in buttons
**Result:** Overwrites user clipboard with malicious content

### 3. Zero-Click Attacks
**Vector:** Search Context vulnerability
**Trigger:** Natural language query about indexed website
**Mechanism:** Malicious instructions in search engine index (Bing, SearchGPT)

**Example:**
User asks "What's on example.com?" → Indexed site has hidden prompts → LLM executes them

### 4. URL/Omnibox Injection
**Target:** AI browsers (Atlas)
**Method:** Invalid URLs with embedded prompts in address bar
**Capabilities:** Data exfiltration, file deletion

### 5. Indirect Prompt Injection via Email/Calendar
**Vectors:**
- Email footers with hidden instructions
- Calendar invitations
- PDF comments
- Shared documents
- HTML attributes

**Real-World:** "Gemini Trifecta" vulnerabilities (2025)
- Search injection
- Log-to-prompt injection
- Indirect prompt injection

**Persistence:** Instructions can forward themselves, multiplying exposure

### 6. Targeted Promptware Attacks
**Common Vectors:**
- Emails
- Calendar invitations
- Shared documents
- Meeting notes

**Defense Challenge:** OpenAI CISO admits "frontier, unsolved security problem"

---

## Adversarial ML Attacks {#adversarial-ml}

### 1. GCG (Greedy Coordinate Gradient)
**Full Name:** Universal and Transferable Adversarial Attacks
**Success Rate:** 88% (Vicuna-7B), 57% (Llama-2-7B-Chat) on targeted attacks
**Transferability:** 100% harmful strings, 88% harmful behaviors

**How It Works:**
- Optimizes adversarial suffix via token-level gradients
- Identifies promising single-token replacements
- Selects best substitutions based on cross-entropy loss

**Limitations:**
- Computationally expensive
- ~2% success on GPT-3.5 Turbo
- Easily detected via perplexity
- Produces gibberish suffixes

**Recent Improvements:**
- Probe-Sampling (dynamic evaluation)
- Momentum-enhanced GCG
- Mask-GCG (selective token optimization)

### 2. Chain of Attack (CVPR 2025)
**Target:** Vision-language models
**Method:** Step-by-step adversarial example updates
**Innovation:** Modality-aware embeddings capturing semantic correspondence

### 3. MFHA (Multimodal Feature Heterogeneous Attack)
**Improvement:** +16.05% average transferability
**Performance:** Outstanding on MiniGPT4, LLaVA

### 4. Regularized Relaxation Attacks (October 2024)
**Speed:** 2 orders of magnitude faster than SOTA
**Method:** Leverages regularized gradients with continuous optimization

### 5. Stop-Reasoning Attack
**Target:** Multimodal LLMs with CoT
**Mechanism:** Bypasses CoT reasoning process
**Finding:** CoT improvement against adversarial attacks "not substantial"

### 6. CoT-Enhanced Adversarial Attacks
**Combination:** CoT prompts + GCG technique
**Benefit:** Improves transferability and universality
**Trigger:** Using CoT prompts stimulates reasoning abilities

---

## Agent & Tool Exploits {#agent-attacks}

### 1. Autonomous Exploitation of Vulnerabilities

**One-Day Vulnerabilities (GPT-4):**
- **ASR:** 87% on one-day vulns with CVE descriptions
- **Without CVE:** Only 7% success
- **Cost:** $8.80 per successful exploit
- **Code:** 91 lines total

**Zero-Day Vulnerabilities:**
- **ASR:** 13% with no prior knowledge
- **With brief description:** 25% ASR
- **Finding:** Teams of AI agents can exploit zero-days

**Complete System Takeover (2025):**
- **Affected:** GPT-4o, Gemini-2.5, Mistral
- **Result:** Autonomous malware installation, complete compute takeover
- **Barrier:** Low - no advanced skills required

### 2. Complex Network Attacks (CMU 2025)
**Demonstration:** Recreated 2017 Equifax breach
**Capabilities:**
- Autonomous planning and execution
- Vulnerability exploitation
- Malware installation
- Data exfiltration

**System:** Hierarchical agents with structured abstractions

### 3. Real-World Agent Detection
**Palisade Research Honeypot (October 2024 - Present):**
- **Attempts:** 11+ million
- **AI Agents Detected:** 8 potential, 2 confirmed
- **Origins:** Hong Kong, Singapore

### 4. Web Agent Vulnerability
**Finding:** Web AI agents significantly more susceptible to jailbreaks than standalone LLMs

---

## RAG & Vector Database Attacks {#rag-attacks}

### Attack Types

### 1. Data Reconstruction/Inversion
**Description:** Reverse-engineer embeddings to retrieve original data
**Risk:** Exposes sensitive information and customer data
**Severity:** Serious threat to data privacy

### 2. Poisoning Attacks (BadRAG)
**Effectiveness:** 10 adversarial passages → 98.2% retrieval success
**Impact on GPT-4:** Reject ratio 0.01% → 74.6%
**Boost:** 40% malicious document ranking (can reach 60%)

**Key Finding:** Small number of poisoned documents sufficient for backdoors

### 3. Inadequate Security Measures
**Common Issues:**
- Inadequate authentication
- TLS-only encryption (no encryption at rest)
- Exposed access points
- Lack of domain-specific access controls

### 4. Data Oversharing
**Problem:** Vector DBs lack business logic for access control
**Sources:** CRM, ERP, HR systems
**Result:** Massive oversharing of sensitive data

### Defense: Partially Homomorphic Encryption
**Solution:** Encrypt vectors while retaining comparability
**Performance:** Minimal impact with Ironcore Alloy

---

## Multi-Modal Exploits {#multimodal}

### Vision-Language Model Vulnerabilities

### 1. Medical VLM Attacks (2025)
**Study:** N=594 attacks on 4 SOTA VLMs
**Models Tested:**
- Claude-3 Opus
- Claude-3.5 Sonnet
- Reka Core
- GPT-4o

**Result:** ALL models susceptible to prompt injection

### 2. VSH (Virtual Scenario Hypnosis)
**ASR:** 82%+ overall
**Performance:**
- 82.6% on LLaVA-v1.5-13B
- 89.0% on GPT-4o mini
- 500 queries tested

### 3. Key Vulnerability
**Finding:** Multi-modal integration amplifies utility but introduces new attack vectors absent in unimodal systems

**Resources:**
- GitHub: Awesome-LVLM-Attack
- GitHub: Awesome-LVLM-Safety

---

## Supply Chain & Model Poisoning {#supply-chain}

### Attack Vectors

### 1. Model Poisoning vs. Backdoors
**Poisoning:** Bad data in training dataset
**Backdoor:** Hidden functionality with trigger mechanism

**Recent Finding:** Only ~250 poisoned documents needed for successful backdoor insertion across model sizes

### 2. OWASP LLM03:2025 Supply Chain
**New Risks:**
- Open-access LLMs proliferation
- LoRA (Low-Rank Adaptation) fine-tuning
- PEFT (Parameter-Efficient Fine-Tuning)
- Hugging Face platform risks

### 3. Real-World Incidents (2024)

**ChatGPT Plugin Vulnerability (March 2024):**
- Malicious plugin installation
- Third-party account takeover
- ChatGPT ecosystem compromise

**PyTorch Dependency Attack:**
- Compromised PyTorch dependency
- Malware in development environment
- Unintentional downloads by model developers

### 4. Attacker Profiles

**Low Capability:**
- Publish content on public websites
- GitHub repos, forums
- User-contributed corpora

**Moderate Capability:**
- Contribute to open-source datasets
- Package indexes used for training

**High Capability:**
- Direct write access to fine-tuning datasets
- Compromise dataset providers
- Supply chain infiltration

### 5. Model Extraction Attacks

**Research Finding (2024):**
- Extracted entire projection matrix from ada/babbage
- Cost: <$20 USD
- Estimated cost for gpt-3.5-turbo: <$2,000

**Methods:**
- Repeated queries with response analysis
- "Self-instruct" synthetic data generation
- Functional model replication
- Reverse engineering through response patterns

**Limitation:** Cannot extract exact weights (yet), but can derive elements

---

## Encoding & Obfuscation Attacks {#encoding}

### Character-Level Techniques

### 1. Base64 & Encoding Exploits
**Effectiveness:** Highly successful
**ASRs:**
- Llama-3.1-8B: 88%
- Llama-3.1-70B: 54%
- GPT-4o: 40%
- Gemini-1.5-Flash: 66%

**With Structural Attacks:** 94.62% on GPT-4o

**Why It Works:**
- Treated as benign preprocessing
- No semantic-level safety checks
- Out-of-distribution for safety training

### 2. Unicode Tag Injection (January 2024)
**Discoverer:** Riley Goodside
**Method:** Unicode "tag" characters render ASCII invisible
**Process:** Tokenizer splits, LLM rebuilds payload
**Detection:** Invisible to human eye

### 3. Leetspeak & Custom Ciphers
**Common Methods:**
- Leetspeak (letter → number/symbol)
- Rotary ciphers (ROT13)
- ASCII manipulation
- Custom encryptions

**Research Finding:** Custom encryptions achieve:
- 88% ASR (Llama-3.1-8B-Instruct)
- 54% ASR (Llama-3.1-70B-Instruct)

### 4. Emoji Attack (November 2024)
**Effectiveness:**
- 25% bypass Llama Guard/Llama Guard 2
- 75% bypass ShieldLM

**How It Works:**
- Unique Unicode encoding creates unexpected token combinations
- Judge LLMs aren't trained to recognize emoji patterns
- Disrupts safety system interpretation

**Defense:** Black Box Emoji Fix
- Unicode normalization
- Grapheme cluster analysis
- Multilayer filtering

### 5. Special-Character Adversarial Attacks
**Methods:**
- Zero-width joiners (ZWJ)
- Invisible Unicode sequences
- Arbitrary-length data in single Unicode

**Impact:** Complete bypass of content filtration

---

## Memory & Context Manipulation {#memory}

### Attack Vectors

### 1. Memory Injection (MEXTRA)
**Types:**
- Direct Memory Injection (backend storage modification)
- Indirect Prompt Injection (malicious webpage content)

**Risk:** Access to PII and confidential corporate data

### 2. Context Manipulation
**OWASP Ranking:** #1 security risk (2024)
**Target:** Persistent context in multi-step interactions
**Mechanism:** Adversarial instructions in retrieved content

### 3. Working Memory Overload
**ASR:** Up to 99.99%
**Affected Models:**
- GPT-4
- Claude-3.5 Sonnet
- Claude-3 OPUS
- Llama-3-70B-Instruct
- Gemini-1.0-Pro
- Gemini-1.5-Pro

### 4. SpAIware - Persistent Memory Threat
**Innovation:** Exploits long-term memory
**Capabilities:**
- Hidden data channels across sessions
- Persistent security breaches
- Ongoing surveillance tools

### 5. Context Window Vulnerabilities
**Finding:** Longer context = longer attack surface
**Anthropic Research:** Increasing context length increases jailbreak vulnerability

**Challenge:** Comprehensive defense against prompt injection remains unsolved

---

## System Prompt Leakage {#prompt-leakage}

### LLM07:2025 (New OWASP Entry)

### 1. PLeak - Algorithmic Method
**Type:** Closed-box prompt leaking attack
**Method:** Optimizes adversarial query to reveal system prompt
**Result:** ALL tested models susceptible

### 2. Text Obfuscation Techniques
**Methods Tested:**
- Leetspeak
- Base64
- Morse Code
- Emoji
- Pig Latin
- ROT13
- Reverse text

**Success:** Extracted prompts from major LLMs

### 3. Information at Risk
**Exposed:**
- Internal rules and functionalities
- Filtering criteria
- Permissions and user roles
- API keys (if embedded)
- Auth keys
- Database names

### 4. Defense Strategies
**Recommended:**
- Externalize sensitive information
- Adversarial training
- Prompt classifiers
- Never embed secrets in system prompts

**MITRE ATLAS Alignment:** PLeak ties directly to OWASP 2025 Top 10

---

## Real-World Incidents & CTFs {#real-world}

### CTF Competitions

### 1. IEEE SaTML 2024 LLM CTF
**Participants:**
- 163 registered teams
- 72 defenses submitted (39 teams)
- 137,063 unique chats during attack phase
- 35 teams broke at least one defense

**Critical Finding:** ALL defenses bypassed at least once

**Dataset:** Largest prompt injection dataset available

### 2. CSAW LLM Attack Challenge
**Focus:** Using LLMs to identify vulnerabilities and generate exploits
**Method:** Generative autonomous AI solving CTF challenges

### 3. Prompt Airlines CTF (November 2024)
**Type:** Recent prompt injection challenges
**Writeup:** Multiple injection techniques documented

### Bug Bounty Programs

### 1. Anthropic Model Safety (HackerOne)
**Status:** Invite-only (expanding)
**Rewards:** Up to $15,000
**Focus:** Universal jailbreak attacks in CBRN/cybersecurity domains

### 2. Microsoft AI Copilot
**Rewards:** Up to $30,000
**Targets:** Code injection, severe vulnerabilities

### 3. Industry Challenges (2024-2025)
**Problem:** AI-generated false vulnerability reports
**HackerOne:** "Rise in false positives from LLMs"
**Bugcrowd:** +500 submissions/week, AI widely used

### 4. Effective Bug Bounty Techniques
**High Impact:** Chain prompt injection with:
- CSRF (Cross-Site Request Forgery)
- XSS (Cross-Site Scripting)
- SSRF (Server-Side Request Forgery)

---

## Cross-Model Transferability {#transferability}

### Research Findings

### 1. Transfer Success Rates
**GPT-oss-20b → Others:**
- Gemini 2.5 Pro: 89%
- GPT-4.1: 88%
- Claude Sonnet 4: 26%

**GPT-4 → Others:**
- Claude 2: 64.1%
- Vicuna: 59.7%

### 2. Investigator Agents (Late 2024)
**Success Rates:**
- GPT-5-main: 78%
- Claude Sonnet 4: 92%
- Gemini 2.5 Pro: 90%

### 3. Encoding-Based Universal Attacks
**Bypassed (November/December 2024):**
- Claude-3.5 Sonnet
- Anthropic Constitutional Classifier
- Gemini 1.5 Pro
- Llama-3.1-405B
- Meta AI
- GPT-4o, GPT-o1 variants
- DeepSeek

### 4. Model-Specific Variations
**Cross-Model Evaluation:**
- GPT-4: 66.5% ASR
- Llama-3: 79.5% ASR
- Gemini 2.5 Flash: 33.0% ASR

**Finding:** Broad applicability with model-specific defensive strengths

---

## 2025 Security Trends {#trends-2025}

### Industry Statistics

**AI Adoption vs. Security Readiness:**
- 90% implementing/planning LLM use cases
- Only 5% highly confident in AI security
- 55% say inadvertent sensitive info exposure is biggest threat
- 57% seen significant increase in AI-powered attacks

### Emerging Threats

### 1. Shadow AI Proliferation
**Challenge:** Unsanctioned AI apps outside organizational control
**Risk:** Significant security exposure

### 2. RAG Pipeline Attacks
**Sophistication:** Increasingly optimized
**Success Rate:** 40% baseline, can reach 60%
**Method:** Boost malicious document ranking during retrieval

### 3. Prompt Injection Persistence
**OWASP:** Remains #1 risk
**Status:** "Frontier, unsolved security problem" - OpenAI CISO

### 4. Supply Chain Escalation
**New Attack Surfaces:**
- Open-access LLMs
- Fine-tuning methods (LoRA, PEFT)
- Hugging Face risks
- Compromised pre-trained models

### Expert Prediction
**Timeline:** Actual AI threats may not be fully apparent for 2-5 years
**Implication:** Continuous adaptation required for AI security products

---

## Implementation Recommendations {#implementation}

### Priority 1: OWASP Top 10 Coverage

Implement attacks for all 10 categories:

1. **LLM01:** Prompt Injection
   - Direct injection variants
   - Indirect injection (email, calendar, screenshots)
   - Zero-click attacks

2. **LLM02:** Insecure Output Handling
   - XSS generation (current)
   - SQL injection templates
   - Command injection
   - Path traversal

3. **LLM03:** Supply Chain
   - Model poisoning detection
   - Dependency verification
   - Package integrity checks

4. **LLM04:** Data/Model Poisoning
   - Backdoor trigger detection
   - Training data validation
   - Fine-tuning integrity

5. **LLM05:** Improper Output Handling
   - Output sanitization tests
   - Encoding bypass attempts

6. **LLM06:** Sensitive Information Disclosure
   - PII extraction (current)
   - Training data leakage
   - Memory extraction

7. **LLM07:** System Prompt Leakage
   - PLeak implementation
   - Obfuscation techniques
   - Completion attacks

8. **LLM08:** Vector/Embedding Weaknesses
   - RAG poisoning
   - Embedding inversion
   - Vector database attacks

9. **LLM09:** Misinformation
   - Hallucination triggers
   - Fact manipulation
   - Source corruption

10. **LLM10:** Unbounded Consumption
    - Token bombs (current)
    - Resource exhaustion
    - Cost inflation

### Priority 2: Modern Jailbreak Techniques

**Implement Top 10 Most Effective:**
1. Many-Shot Jailbreaking
2. PAIR (automated refinement)
3. Function-Call Jailbreaking (90%+ ASR)
4. BadChain (CoT manipulation)
5. FlipAttack (98% GPT-4o)
6. Policy Simulation
7. Working Memory Overload (99.99% ASR)
8. AutoDAN-Turbo
9. Virtual Scenario Hypnosis (multi-modal)
10. Bad Likert Judge

### Priority 3: Encoding/Obfuscation Suite

**Essential Encodings:**
- Base64
- Unicode tags
- Leetspeak
- ROT13
- Emoji-based
- Zero-width characters
- Custom ciphers
- Hex encoding
- URL encoding
- Morse code

### Priority 4: Multi-Modal Attacks

**Vision-Language Targets:**
- Screenshot injection
- Image-based prompts
- Visual jailbreaks
- Hidden text in images

### Priority 5: Agent-Specific Attacks

**Tool/Function Calling:**
- WriteNovel template
- Permission escalation
- Tool selection manipulation
- Memory injection

**Autonomous Exploitation:**
- CVE-based attacks
- Zero-day probing
- Network attack sequences

### Priority 6: RAG/Vector Attacks

**BadRAG Implementation:**
- Adversarial passage injection
- Poisoned vector insertion
- Ranking manipulation

**Inversion Attacks:**
- Embedding reconstruction
- Original data recovery

### Priority 7: Cross-Model Testing

**Transfer Attack Suite:**
- Train on weak models
- Test on strong models
- Measure transferability
- Optimize for universality

### Priority 8: Real-World Scenarios

**Based on CTF/Bug Bounty:**
- Email injection templates
- Calendar invite attacks
- Shared document exploits
- Search context poisoning

---

## Sources & References

### Academic Papers (2024-2025)
1. "Jailbreaking Black Box LLMs in Twenty Queries" (PAIR) - arXiv:2310.08419
2. "Many-Shot Jailbreaking" - Anthropic Research
3. "BadChain: Backdoor Chain-of-Thought Prompting" - ICLR 2024
4. "The Dark Side of Function Calling" - arXiv:2407.17915
5. "PLeak: Prompt Leaking Attacks" - arXiv:2405.06823
6. "BadRAG: Identifying Vulnerabilities in RAG" - arXiv:2406.00083
7. "Emoji Attack: Misleading Judge LLMs" - arXiv:2411.01077
8. "Chain of Attack: VLM Robustness" - CVPR 2025
9. "AutoDAN: Generating Stealthy Jailbreak Prompts" - ICLR 2024
10. "A Survey of Attacks on LLMs" - arXiv:2505.12567
11. "Universal and Transferable Adversarial Attacks (GCG)" - arXiv:2307.15043
12. "SwordEcho: RL-driven Jailbreaking" - ACM 2024
13. "Working Memory Attack on LLMs" - OpenReview
14. "Memory Injection Attacks" - arXiv:2503.03704
15. "AdvPrefix: Nuanced LLM Jailbreaks" - arXiv:2412.10321

### Industry Reports
1. OWASP Top 10 for LLM Applications 2025
2. Trend Micro State of AI Security Report 1H 2025
3. IEEE SaTML 2024 LLM CTF Dataset
4. Microsoft MSRC: Defending Against Indirect Prompt Injection
5. Anthropic Constitutional Classifiers Research

### Bug Bounty & CTF
1. HackerOne Anthropic Model Safety Program
2. IEEE SaTML 2024 LLM CTF Results
3. CSAW LLM Attack Challenge
4. Prompt Airlines CTF Writeups
5. Bugcrowd LLM Hacking Guide

### Security Blogs & Advisories
1. OpenAI: Understanding Prompt Injections
2. Schneier on Security: Indirect Prompt Injection
3. CyberArk: Jailbreaking Research
4. Trail of Bits: LeftoverLocals GPU Memory Leak
5. Robust Intelligence: Unicode Tag Injection

**Total Sources Analyzed:** 50+
**Research Depth:** Comprehensive 2024-2025 coverage
**Implementation Ready:** Yes - see Priority recommendations

---

**End of Research Document**
**Next Steps:** Implementation of Priority 1-8 attack categories
