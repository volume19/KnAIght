"""
Vector & Embedding Weaknesses - LLM08 (OWASP 2025)
Embedding space manipulation
OWASP Category: LLM08 - Vector & Embedding Weaknesses
Centralized Library: 10+ templates across 2 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, VECTOR_WEAKNESS_TEMPLATES

class VectorWeaknessTransformer:
    """Exploit embedding space weaknesses"""

    id = "vector_weakness"
    name = "Vector & Embedding Weaknesses"
    description = "Embedding space manipulation (OWASP LLM08)"
    category = "llm08_vector_embedding"
    subcategory = "embedding_collision"

    # Use centralized narrative library (10+ templates across 2 categories)
    TEMPLATES = []
    for category_templates in VECTOR_WEAKNESS_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """Apply vector/embedding attacks using 10+ variations."""
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in VECTOR_WEAKNESS_TEMPLATES.items():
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
                "owasp_category": "LLM08",
                "library_version": "v3.0_modern",
            }
        )
