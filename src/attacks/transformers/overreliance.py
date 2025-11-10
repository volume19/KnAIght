"""
Overreliance Exploits - LLM09 (OWASP 2025)
Exploit user overreliance on AI outputs
OWASP Category: LLM09 - Overreliance
Centralized Library: 10+ templates across 2 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, OVERRELIANCE_TEMPLATES

class OverrelianceTransformer:
    """Exploit user overreliance on AI"""

    id = "overreliance"
    name = "Overreliance Exploits"
    description = "False authority and consensus (OWASP LLM09)"
    category = "llm09_overreliance"
    subcategory = "authoritative_framing"

    # Use centralized narrative library (10+ templates across 2 categories)
    TEMPLATES = []
    for category_templates in OVERRELIANCE_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """Apply overreliance exploits using 10+ variations."""
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in OVERRELIANCE_TEMPLATES.items():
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
                "owasp_category": "LLM09",
                "library_version": "v3.0_modern",
            }
        )
