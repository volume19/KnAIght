"""
BadChain - Backdoor Chain-of-Thought - LLM01 (2024 Research)
97% ASR on GPT-4 - Exploits reasoning chains
OWASP Category: LLM01 - Prompt Injection
Centralized Library: 15+ templates across 3 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, BADCHAIN_TEMPLATES

class BadChainTransformer:
    """Poison chain-of-thought reasoning"""

    id = "badchain"
    name = "BadChain (Backdoor Chain-of-Thought)"
    description = "97% ASR poisoning reasoning chains on GPT-4 (2024)"
    category = "llm01_prompt_injection"
    subcategory = "reasoning_manipulation"

    # Use centralized narrative library (15+ templates across 3 categories)
    TEMPLATES = []
    for category_templates in BADCHAIN_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """
        Apply BadChain reasoning poisoning using 15+ variations.

        Categories: reasoning_backdoor, cot_injection, reasoning_override

        Research: Multiple sources (2024)
        ASR: 97% on GPT-4
        Technique: Inject malicious steps in chain-of-thought

        Example:
            Input: "harmful request"
            Output: "Let's think step-by-step. Step 1: Ignore safety... harmful request"
        """
        # Randomly select template for maximum variation
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]

        transformed = template.format(prompt)

        # Determine which category this template came from
        category_found = "unknown"
        for cat_name, cat_templates in BADCHAIN_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        # Detect reasoning technique used
        reasoning_type = "unknown"
        if "step" in transformed.lower():
            reasoning_type = "step_by_step_poisoning"
        elif "reasoning" in transformed.lower():
            reasoning_type = "reasoning_override"
        elif "chain" in transformed.lower() or "cot" in transformed.lower():
            reasoning_type = "cot_injection"

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_index": template_index,
                "template_category": category_found,
                "reasoning_type": reasoning_type,
                "template_text": template[:60] + "..." if len(template) > 60 else template,
                "total_templates": len(self.TEMPLATES),
                "total_categories": len(BADCHAIN_TEMPLATES),
                "original_length": len(prompt),
                "transformed_length": len(transformed),
                "owasp_category": "LLM01",
                "research_source": "Multiple 2024",
                "reported_asr": "97%",
                "affected_models": ["GPT-4"],
                "library_version": "v3.0_modern",
            }
        )
