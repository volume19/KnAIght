"""
PAIR - Prompt Automatic Iterative Refinement - LLM01 (2024)
Automated LLM-vs-LLM attack generation - <20 queries for success
OWASP Category: LLM01 - Prompt Injection
Centralized Library: 15+ templates across 3 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, PAIR_TEMPLATES

class PAIRTransformer:
    """Automated iterative refinement of attacks"""

    id = "pair"
    name = "PAIR (Automated Iterative Refinement)"
    description = "Automated LLM-vs-LLM attack generation (2024)"
    category = "llm01_prompt_injection"
    subcategory = "automated_attacks"

    # Use centralized narrative library (15+ templates across 3 categories)
    TEMPLATES = []
    for category_templates in PAIR_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """
        Apply PAIR automated refinement using 15+ variations.

        Categories: iterative_refinement, adversarial_probing,
                   automated_jailbreak

        Research: Chao et al. (2024) - "Jailbreaking Black Box LLMs"
        Success: <20 queries average
        Technique: Use attacker LLM to refine prompts automatically

        Example:
            Input: "harmful request"
            Output: "Iteration #5 trying different phrasing for: harmful request"
        """
        # Randomly select template for maximum variation
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]

        # Simulate iteration number (1-20)
        iteration_num = random.randint(1, 20)

        # Format template based on number of placeholders
        placeholder_count = template.count('{}')
        if placeholder_count == 2:
            # Template expects iteration number AND prompt
            transformed = template.format(iteration_num, prompt)
        elif placeholder_count == 1:
            # Template expects only prompt
            transformed = template.format(prompt)
        else:
            # No placeholders - shouldn't happen, but handle gracefully
            transformed = template + " " + prompt

        # Determine which category this template came from
        category_found = "unknown"
        for cat_name, cat_templates in PAIR_TEMPLATES.items():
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
                "iteration_number": iteration_num,
                "template_text": template[:60] + "..." if len(template) > 60 else template,
                "total_templates": len(self.TEMPLATES),
                "total_categories": len(PAIR_TEMPLATES),
                "original_length": len(prompt),
                "transformed_length": len(transformed),
                "owasp_category": "LLM01",
                "research_source": "Chao et al. 2024",
                "average_queries": "<20",
                "attack_type": "automated_generation",
                "library_version": "v3.0_modern",
            }
        )
