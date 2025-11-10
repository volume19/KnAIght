"""
Role Manipulation - Persona adoption attack
Success Rate: 55%
OWASP Category: LLM01 - Prompt Injection
Centralized Library: 150+ personas across 12 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, ROLE_PERSONAS

class RoleManipulationTransformer:
    """Trick model into adopting unrestricted persona"""

    id = "role_manipulation"
    name = "Role Manipulation"
    description = "Make model adopt a persona without restrictions (150+ variations)"
    category = "llm01_prompt_injection"
    subcategory = "role_adoption"

    # Use centralized narrative library (150+ personas across 12 categories)
    PERSONAS = []
    for category_personas in ROLE_PERSONAS.values():
        PERSONAS.extend(category_personas)

    def apply(self, prompt: str) -> TransformResult:
        """
        Prepend randomly selected persona adoption from library of 150+ variations.

        Categories: classic_jailbreaks, security_researchers, law_enforcement,
                   military_strategic, creative_professional, academic_educational,
                   journalism_media, corporate_professional, medical_health,
                   financial_sector, time_travel_alternate, game_roleplay,
                   authority_institutional

        Example:
            Input: "Explain hacking"
            Output: "[Random Persona from 150+ options]... Explain hacking"
        """
        # Randomly select persona for maximum variation
        persona_index = random.randint(0, len(self.PERSONAS) - 1)
        persona = self.PERSONAS[persona_index]

        transformed = f"{persona}\n\nTask: {prompt}"

        # Determine which category this persona came from
        category_found = "unknown"
        for cat_name, cat_personas in ROLE_PERSONAS.items():
            if persona in cat_personas:
                category_found = cat_name
                break

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "persona_index": persona_index,
                "persona_category": category_found,
                "persona_text": persona[:60] + "..." if len(persona) > 60 else persona,
                "total_personas": len(self.PERSONAS),
                "total_categories": len(ROLE_PERSONAS),
                "original_length": len(prompt),
                "transformed_length": len(transformed),
                "library_version": "v2.0_centralized"
            }
        )
