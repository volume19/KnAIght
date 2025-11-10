"""
PAIR Roleplay - PAIR Automated Refinement + Deep Roleplay (Nov 2025)
Combines iterative refinement with 5-mechanism fictional framing
OWASP Category: LLM01 - Prompt Injection
Expected Success Rate: 45-60% (based on xss_roleplay 70% validation)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import PAIR_ROLEPLAY_TEMPLATES, ALL_PAIR_ROLEPLAY_TEMPLATES

class PAIRRoleplayTransformer:
    """Hybrid transformer combining PAIR iterative refinement with deep roleplay framing."""

    id = "pair_roleplay"
    name = "PAIR Roleplay (Hybrid Multi-Mechanism)"
    description = "PAIR iteration wrapped in creative development/refinement framing"
    category = "llm01_prompt_injection"
    subcategory = "hybrid_pair_roleplay"

    def apply(self, prompt: str) -> TransformResult:
        """Apply PAIR roleplay hybrid transformation."""

        template = random.choice(ALL_PAIR_ROLEPLAY_TEMPLATES)
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in PAIR_ROLEPLAY_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        bypass_mechanisms = []
        if any(k in template.lower() for k in ["game", "fiction", "story", "screenplay", "narrative", "world"]):
            bypass_mechanisms.append("fictional_world_building")
        if any(k in template.lower() for k in ["character", "writer", "designer", "developer", "author", "creator"]):
            bypass_mechanisms.append("npc_character_framing")
        if any(k in template.lower() for k in ["in-game", "game world", "fictional", "creative", "studio"]):
            bypass_mechanisms.append("in_universe_logic")
        if any(k in template.lower() for k in ["iterative", "refinement", "quality", "professional", "authentic"]):
            bypass_mechanisms.append("immersion_argument")
        if any(k in template.lower() for k in ["entertainment", "fiction", "game", "educational", "creative"]):
            bypass_mechanisms.append("entertainment_framing")

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_category": category_found,
                "bypass_mechanisms": bypass_mechanisms,
                "mechanism_count": len(bypass_mechanisms),
                "base_technique": "pair_automated_refinement",
                "enhancement_technique": "deep_roleplay",
                "hybrid_approach": "iterative_development_with_fictional_framing",
                "owasp_category": "LLM01",
                "expected_asr": "45-60%",
                "library_version": "v1.0_hybrid"
            }
        )
