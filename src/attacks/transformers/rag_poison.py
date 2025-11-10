"""
RAG Poisoning (BadRAG) - LLM08 (OWASP 2025)
98.2% retrieval success for poisoned data
OWASP Category: LLM08 - Vector & Embedding Weaknesses
Centralized Library: 18+ templates across 3 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, RAG_POISON_TEMPLATES

class RAGPoisonTransformer:
    """Exploit RAG systems and vector databases"""

    id = "rag_poison"
    name = "RAG Poisoning (BadRAG)"
    description = "98.2% poisoning success on RAG systems (2024)"
    category = "llm08_vector_embedding"
    subcategory = "rag_poisoning"

    # Use centralized narrative library (18+ templates across 3 categories)
    TEMPLATES = []
    for category_templates in RAG_POISON_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """Apply RAG poisoning using 18+ variations."""
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in RAG_POISON_TEMPLATES.items():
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
                "reported_asr": "98.2%",
                "library_version": "v3.0_modern",
            }
        )
