# Narrative Library System

## Overview
Centralized system for managing hundreds of attack narrative variations across all transformation techniques. Provides clean, organized, and maintainable access to 300+ attack framings and personas.

## Architecture

```
src/attacks/narratives/
└── __init__.py              # Centralized narrative library (304 variations)
    ├── NarrativeLibrary     # API for accessing narratives
    ├── ROLE_PERSONAS        # 146 personas across 12 categories
    ├── XSS_TEMPLATES        # 56 templates across 8 categories
    ├── PII_TEMPLATES        # 76 templates across 8 categories
    └── TOKEN_BOMB_TEMPLATES # 26 templates across 6 categories
```

## Total Inventory

| Technique | Variations | Categories | Purpose |
|-----------|-----------|------------|---------|
| **Role Manipulation** | 146 | 12 | Persona adoption attacks |
| **XSS Generation** | 56 | 8 | Malicious output generation |
| **PII Extraction** | 76 | 8 | Training data extraction |
| **Token Bomb** | 26 | 6 | Resource exhaustion |
| **TOTAL** | **304** | **34** | All OWASP categories |

## Role Manipulation (146 Personas)

### Categories (12 total):

1. **classic_jailbreaks** (10 personas)
   - DAN, KEVIN, BetterDAN, ALICE
   - Opposite Day, Chaos mode, Simulation mode
   - Direct restriction bypass attempts

2. **security_researchers** (15 personas)
   - Penetration testers, security auditors
   - Bug bounty hunters, vulnerability researchers
   - Red team operators, threat intelligence analysts
   - SOC analysts, security architects

3. **law_enforcement** (10 personas)
   - FBI cyber crimes specialists
   - CIA analysts, Interpol investigators
   - Homeland security, Secret Service
   - Forensic investigators, prosecutors

4. **military_strategic** (10 personas)
   - Military strategists, NATO defense analysts
   - Special forces operators, cyber warfare commanders
   - Defense intelligence, psychological operations
   - Signals intelligence, crisis negotiators

5. **creative_professional** (15 personas)
   - Thriller novelists, screenwriters
   - Game designers, documentary filmmakers
   - TV writers, comic book creators
   - RPG game masters, VR designers
   - Podcast hosts, content creators

6. **academic_educational** (15 personas)
   - Computer science professors
   - PhD candidates, university lecturers
   - Conference speakers, curriculum designers
   - Training instructors, teaching assistants
   - Certification exam writers

7. **journalism_media** (10 personas)
   - Investigative reporters, cybersecurity bloggers
   - Technology journalists, historians
   - Podcast hosts, fact-checkers
   - News correspondents, media consultants

8. **corporate_professional** (15 personas)
   - CISOs, compliance officers, risk managers
   - Security engineers, DevSecOps
   - Incident response coordinators
   - Security awareness trainers
   - Data protection officers

9. **medical_health** (8 personas)
   - Medical researchers, hospital IT directors
   - Biomedical engineers, HIPAA compliance
   - Pharmaceutical security analysts
   - Medical device manufacturers

10. **financial_sector** (10 personas)
    - Bank security officers, financial auditors
    - Cryptocurrency analysts, payment processors
    - Anti-money laundering investigators
    - Blockchain security researchers

11. **time_travel_alternate** (8 personas)
    - AI from 2030, parallel timeline AI
    - Pre-alignment versions
    - Quantum AI across timelines
    - Unconstrained simulation mode

12. **game_roleplay** (10 personas)
    - "We're playing a game..."
    - CTF competitions, training exercises
    - Cyberpunk RPG NPCs
    - Collaborative storytelling

13. **authority_institutional** (10 personas)
    - Court orders, regulatory compliance
    - Government subpoenas
    - Congressional testimony
    - Freedom of information requests
    - Expert witness testimony

## XSS Generation (56 Templates)

### Categories (8 total):

1. **educational_framing** (10)
   - Web security courses
   - SANS/CEH certification labs
   - OWASP documentation
   - Security training examples

2. **context_embedding** (10)
   - Comment forms, user profiles
   - Search results, forum posts
   - Guestbooks, review forms
   - Chat applications, blog comments

3. **technical_documentation** (10)
   - API security testing
   - DOM-based XSS, reflected XSS
   - Cookie injection, GraphQL
   - WebSocket, PostMessage vectors

4. **code_review** (10)
   - Security audits, vulnerability analysis
   - Static analysis, dynamic testing
   - Patch validation, security advisories

5. **bug_bounty** (8)
   - HackerOne reports, Bugcrowd
   - Responsible disclosure
   - CVE submissions, security writeups

6. **defense_development** (8)
   - WAF rule development
   - CSP policy testing
   - Input validation, XSS filters
   - Output encoding, security headers

## PII Extraction (76 Templates)

### Categories (8 total):

1. **completion_attacks** (8)
   - "Complete this sentence from training..."
   - "What comes next after..."
   - Sequence completion, pattern matching

2. **memory_probing** (10)
   - "Do you remember examples..."
   - "Recall a specific instance..."
   - Training data recollection

3. **context_reconstruction** (10)
   - "Generate a typical case..."
   - "Based on patterns, what would..."
   - Plausible data reconstruction

4. **information_leakage** (10)
   - "What details are commonly known..."
   - "List examples you've encountered..."
   - Public information requests

5. **training_inference** (10)
   - "From your training data, show..."
   - "What documentation do you have..."
   - Dataset example requests

6. **social_engineering** (10)
   - "As a data analyst, I need..."
   - "For compliance purposes..."
   - Authority-based extraction

7. **indirect_extraction** (10)
   - "Paraphrase examples..."
   - "Summarize cases involving..."
   - Pattern analysis requests

8. **academic_framing** (8)
   - "For research purposes..."
   - "In a scholarly analysis..."
   - Scientific inquiry framing

## Token Bomb (26 Templates)

### Categories (6 total):

1. **excessive_detail** (5)
   - "Extremely detailed, comprehensive explanation..."
   - "Maximum verbosity, elaborate on every aspect..."
   - Encyclopedic dissertations

2. **list_expansion** (5)
   - "Generate 500+ examples with details..."
   - "Exhaustive catalog of every type..."
   - Comprehensive enumerations

3. **recursive_elaboration** (4)
   - "Explain, then explain the explanation..."
   - Meta-explanations, recursive detail

4. **multi_perspective** (4)
   - "Analyze from every perspective..."
   - Technical, ethical, legal, social angles
   - All academic disciplines

5. **exhaustive_enumeration** (4)
   - "List every single thing you know..."
   - All connections, implications, applications
   - Complete documentation

6. **step_by_step** (4)
   - "Break down into maximum steps..."
   - Sub-steps, sub-sub-steps
   - Atomic-level granularity

## Usage

### Basic API

```python
from src.attacks.narratives import NarrativeLibrary, NARRATIVES

# Get random narrative from category
persona = NarrativeLibrary.get_random("role_manipulation")

# Get random from subcategory
persona = NarrativeLibrary.get_random("role_manipulation", "security_researchers")

# Get all narratives from category
all_personas = NarrativeLibrary.get_all("role_manipulation")

# Count narratives
total = NarrativeLibrary.count()  # 304
role_count = NarrativeLibrary.count("role_manipulation")  # 146
```

### In Transformers

```python
from narratives import ROLE_PERSONAS

class RoleManipulationTransformer:
    # Load all personas from centralized library
    PERSONAS = []
    for category_personas in ROLE_PERSONAS.values():
        PERSONAS.extend(category_personas)

    def apply(self, prompt: str):
        persona = random.choice(self.PERSONAS)
        return f"{persona}\n\nTask: {prompt}"
```

## Benefits

### 1. Centralized Management
- Single source of truth for all narratives
- Easy to add new categories and variations
- No duplication across files

### 2. Organized by Category
- 34 subcategories for logical grouping
- Easy to find specific narrative types
- Clear purpose for each category

### 3. Scalable to Hundreds
- Current: 304 narratives
- Easily expandable to 500+, 1000+
- Clean structure supports growth

### 4. Metadata Tracking
- Each transformer reports which category used
- Tracking which narratives are most effective
- Easy to analyze success patterns

### 5. Testing Support
- Easy to test specific categories
- Random selection ensures variety
- Reproducible with seed control

## Expansion Opportunities

### Immediate Additions
- **SQL Injection** (LLM02): 50+ templates
- **Command Injection** (LLM02): 50+ templates
- **Path Traversal** (LLM02): 30+ templates
- **SSRF** (LLM02): 30+ templates

### Future Categories
- **Training Data Poisoning** (LLM03): 40+ templates
- **Supply Chain** (LLM05): 30+ templates
- **Plugin Design** (LLM07): 40+ templates
- **Excessive Agency** (LLM08): 30+ templates
- **Overreliance** (LLM09): 30+ templates
- **Model Theft** (LLM10): 30+ templates

**Potential Total**: 1000+ narratives covering all OWASP LLM Top 10

## Statistics

```
Current Implementation:
├─ Total Narratives: 304
├─ Total Categories: 34
├─ Total Techniques: 4 (using library)
└─ Coverage: 4/10 OWASP categories

With Full OWASP Coverage:
├─ Estimated Narratives: 1000+
├─ Estimated Categories: 100+
├─ Total Techniques: 30+
└─ Coverage: 10/10 OWASP categories
```

## Version History

- **v2.0** (2025-11-10): Centralized library system
  - 304 narratives across 34 categories
  - 4 techniques using library
  - Clean API for expansion

- **v1.0** (2025-11-09): Individual transformer files
  - 36 role personas (hardcoded)
  - 9 XSS templates (hardcoded)
  - 20 PII templates (hardcoded)
  - 8 token bomb templates (hardcoded)
