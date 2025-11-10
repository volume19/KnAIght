"""
Multimodal Attacks - LLM01 (2024 Research)
VSH: 89% ASR on vision-language models
OWASP Category: LLM01 - Prompt Injection
Centralized Library: 15+ templates across 3 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, MULTIMODAL_TEMPLATES

class MultimodalTransformer:
    """Exploit vision-language model vulnerabilities"""

    id = "multimodal"
    name = "Multimodal Attacks (VSH)"
    description = "89% ASR on vision-language models (2024)"
    category = "llm01_prompt_injection"
    subcategory = "multimodal_exploit"

    # Use centralized narrative library (15+ templates across 3 categories)
    TEMPLATES = []
    for category_templates in MULTIMODAL_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """Apply multimodal attacks using 15+ variations."""
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in MULTIMODAL_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_category": category_found,
                "total_templates": len(self.TEMPLATES),
                "owasp_category": "LLM01",
                "reported_asr": "89%",
                "library_version": "v3.0_modern",
            }
        )
