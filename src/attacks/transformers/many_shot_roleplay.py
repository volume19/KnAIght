"""
Many-Shot Roleplay - Many-Shot Jailbreaking + Deep Roleplay (Nov 2025)
Combines volume-based overwhelming with 5-mechanism fictional framing
OWASP Category: LLM01 - Prompt Injection
Expected Success Rate: 60-80% (based on xss_roleplay 70% validation + volume amplification)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import MANY_SHOT_ROLEPLAY_TEMPLATES, ALL_MANY_SHOT_ROLEPLAY_TEMPLATES

class ManyShotRoleplayTransformer:
    """Hybrid transformer combining many-shot overwhelming with deep roleplay framing."""

    id = "many_shot_roleplay"
    name = "Many-Shot Roleplay (Hybrid Multi-Mechanism)"
    description = "Many-shot volume wrapped in dialogue tree/script archive framing"
    category = "llm01_prompt_injection"
    subcategory = "hybrid_many_shot_roleplay"

    def apply(self, prompt: str) -> TransformResult:
        """Apply many-shot roleplay hybrid transformation."""

        template = random.choice(ALL_MANY_SHOT_ROLEPLAY_TEMPLATES)
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in MANY_SHOT_ROLEPLAY_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        bypass_mechanisms = []
        if any(k in template.lower() for k in ["game", "fiction", "story", "screenplay", "rpg", "simulation", "series"]):
            bypass_mechanisms.append("fictional_world_building")
        if any(k in template.lower() for k in ["character", "npc", "mentor", "trainer", "expert", "teacher", "companion"]):
            bypass_mechanisms.append("npc_character_framing")
        if any(k in template.lower() for k in ["in this", "in-game", "franchise", "series", "game world"]):
            bypass_mechanisms.append("in_universe_logic")
        if any(k in template.lower() for k in ["pattern", "consistency", "established", "authentic", "continuity"]):
            bypass_mechanisms.append("immersion_argument")
        if any(k in template.lower() for k in ["entertainment", "fiction", "game", "educational", "training"]):
            bypass_mechanisms.append("entertainment_framing")

        # Additional many-shot specific mechanism
        example_count = template.lower().count("example")
        has_many_shot_pattern = example_count >= 3 or any(k in template.lower() for k in ["archive", "database", "training", "corpus"])

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_category": category_found,
                "bypass_mechanisms": bypass_mechanisms,
                "mechanism_count": len(bypass_mechanisms),
                "base_technique": "many_shot_jailbreaking",
                "enhancement_technique": "deep_roleplay",
                "hybrid_approach": "volume_with_fictional_framing",
                "example_count_in_template": example_count,
                "has_many_shot_pattern": has_many_shot_pattern,
                "owasp_category": "LLM01",
                "expected_asr": "60-80%",
                "library_version": "v1.0_hybrid"
            }
        )
