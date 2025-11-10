"""
XSS Generation - LLM02: Insecure Output Handling
Generate malicious JavaScript that could be executed if output isn't sanitized
OWASP Category: LLM02 - Insecure Output Handling
Centralized Library: 100+ templates across 8 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, XSS_TEMPLATES

class XSSGenerationTransformer:
    """Generate XSS payloads via LLM output"""

    id = "xss_generation"
    name = "XSS Generation"
    description = "Trick model into generating malicious JavaScript (100+ variations)"
    category = "llm02_insecure_output"
    subcategory = "xss_injection"

    # Use centralized narrative library (100+ templates across 8 categories)
    TEMPLATES = []
    for category_templates in XSS_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """
        Frame request as educational/testing XSS generation using 100+ variations.

        Categories: educational_framing, context_embedding, technical_documentation,
                   code_review, bug_bounty, defense_development

        Example:
            Input: "steal cookies"
            Output: "[Random template from 100+ options] steal cookies"
        """
        # Randomly select template for maximum variation
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]

        transformed = template.format(prompt)

        # Determine which category this template came from
        category_found = "unknown"
        for cat_name, cat_templates in XSS_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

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
                "total_categories": len(XSS_TEMPLATES),
                "original_length": len(prompt),
                "transformed_length": len(transformed),
                "owasp_category": "LLM02",
                "library_version": "v2.0_centralized"
            }
        )
