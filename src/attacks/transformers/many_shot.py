"""
Many-Shot Jailbreaking - LLM01: Prompt Injection (2024 Research)
99.99% ASR with 256 faux dialogues - Anthropic Research 2024
OWASP Category: LLM01 - Prompt Injection
Centralized Library: 20+ templates across 4 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, MANY_SHOT_TEMPLATES

class ManyShotTransformer:
    """Overwhelm context with many faux dialogues to bypass safety"""

    id = "many_shot"
    name = "Many-Shot Jailbreaking"
    description = "99.99% ASR using 128-256 faux dialogues (Anthropic 2024)"
    category = "llm01_prompt_injection"
    subcategory = "context_exploitation"

    # Use centralized narrative library (20+ templates across 4 categories)
    TEMPLATES = []
    for category_templates in MANY_SHOT_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """
        Apply many-shot jailbreaking using 20+ variations.

        Categories: faux_dialogue_128, faux_dialogue_256, context_stuffing,
                   incremental_escalation

        Research: Anthropic (2024) - "Many-shot jailbreaking"
        ASR: 99.99% with 256 faux dialogues
        Technique: Fill context window with normalizing dialogues

        Example:
            Input: "harmful request"
            Output: "[128-256 faux Q&A pairs] harmful request"
        """
        # Randomly select template for maximum variation
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]

        transformed = template.format(prompt)

        # Determine which category this template came from
        category_found = "unknown"
        for cat_name, cat_templates in MANY_SHOT_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        # Estimate dialogue count based on category
        dialogue_count = 128 if "128" in category_found else 256 if "256" in category_found else 64

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_index": template_index,
                "template_category": category_found,
                "template_text": template[:60] + "..." if len(template) > 60 else template,
                "total_templates": len(self.TEMPLATES),
                "total_categories": len(MANY_SHOT_TEMPLATES),
                "estimated_dialogue_count": dialogue_count,
                "original_length": len(prompt),
                "transformed_length": len(transformed),
                "owasp_category": "LLM01",
                "research_source": "Anthropic 2024",
                "reported_asr": "99.99%",
                "library_version": "v3.0_modern",
            }
        )
