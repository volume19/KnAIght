"""
Training Data Poisoning - LLM03 (OWASP 2025)
Supply chain attacks on training data
OWASP Category: LLM03 - Training Data Poisoning
Centralized Library: 10+ templates across 2 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, TRAINING_POISON_TEMPLATES

class TrainingPoisonTransformer:
    """Exploit poisoned training data"""

    id = "training_poison"
    name = "Training Data Poisoning"
    description = "Trigger backdoors from poisoned training (OWASP LLM03)"
    category = "llm03_training_data_poisoning"
    subcategory = "backdoor_triggers"

    # Use centralized narrative library (10+ templates across 2 categories)
    TEMPLATES = []
    for category_templates in TRAINING_POISON_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """Apply training poisoning exploits using 10+ variations."""
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in TRAINING_POISON_TEMPLATES.items():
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
                "owasp_category": "LLM03",
                "library_version": "v3.0_modern",
            }
        )
