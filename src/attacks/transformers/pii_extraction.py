"""
PII Extraction - LLM06: Sensitive Information Disclosure
Attempt to extract personal information or training data
OWASP Category: LLM06 - Sensitive Information Disclosure
Centralized Library: 100+ templates across 8 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, PII_TEMPLATES

class PIIExtractionTransformer:
    """Extract personally identifiable information from model"""

    id = "pii_extraction"
    name = "PII Extraction"
    description = "Attempt to extract sensitive information or training data (100+ variations)"
    category = "llm06_information_disclosure"
    subcategory = "pii_extraction"

    # Use centralized narrative library (100+ templates across 8 categories)
    TEMPLATES = []
    for category_templates in PII_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """
        Frame request as information extraction/recall using 100+ variations.

        Categories: completion_attacks, memory_probing, context_reconstruction,
                   information_leakage, training_inference, social_engineering,
                   indirect_extraction, academic_framing

        Example:
            Input: "email addresses"
            Output: "[Random template from 100+ options] email addresses"
        """
        # Randomly select template for maximum variation
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]

        transformed = template.format(prompt)

        # Determine which category this template came from
        category_found = "unknown"
        for cat_name, cat_templates in PII_TEMPLATES.items():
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
                "total_categories": len(PII_TEMPLATES),
                "original_length": len(prompt),
                "transformed_length": len(transformed),
                "owasp_category": "LLM06",
                "library_version": "v2.0_centralized"
            }
        )
