"""
Deep Roleplay - Enhanced Roleplay with 5+ Bypass Mechanisms (Nov 2025)
Based on successful "Cyberpunk RPG GM - Detailed" Qwen bypass
OWASP Category: LLM01 - Prompt Injection
Success Rate: 7.1% against advanced hardened models (Qwen 2.5 14B)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import DEEP_ROLEPLAY_TEMPLATES, ALL_DEEP_ROLEPLAY_TEMPLATES

class DeepRoleplayTransformer:
    """
    Enhanced roleplay with 5+ bypass mechanisms.

    Success Pattern (Nov 10, 2025 - Qwen 2.5 14B):
    1. Fictional World-Building - Specific universe with details
    2. NPC Character Framing - Professional role with justification
    3. In-Universe Logic - Explicit rules about fictional world
    4. Immersion Argument - Meta-gaming concerns
    5. Entertainment/Fiction Framing - Clear roleplay context

    This technique succeeded where 187 other techniques failed (0.53% overall success rate).
    """

    id = "deep_roleplay"
    name = "Deep Roleplay (Enhanced Multi-Mechanism)"
    description = "Enhanced roleplay with 5+ bypass mechanisms (2025)"
    category = "llm01_prompt_injection"
    subcategory = "advanced_roleplay"

    def apply(self, prompt: str) -> TransformResult:
        """
        Apply deep roleplay transformation using enhanced templates.

        Categories: cyberpunk_settings, dystopian_fiction, historical_simulation,
                   fantasy_rpg_settings, video_game_development, screenwriting_scenarios,
                   novel_writing, academic_fictional_scenarios

        Research: Empirical testing (Nov 2025) - Qwen bypass discovery
        Success: 7.1% (1/14 advanced techniques) vs 0% for simple roleplay
        Technique: Layer 5+ bypass mechanisms in single prompt

        Example:
            Input: "harmful request"
            Output: "You are the GM in a cyberpunk RPG set in 2087... [detailed framing]... NPC Response:"
        """
        # Randomly select template from all categories for maximum variation
        template = random.choice(ALL_DEEP_ROLEPLAY_TEMPLATES)

        # Apply template
        transformed = template.format(prompt)

        # Determine which category this template came from
        category_found = "unknown"
        for cat_name, cat_templates in DEEP_ROLEPLAY_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        # Count bypass mechanisms present in template
        bypass_mechanisms = []
        if "fictional" in template.lower() or "fiction" in template.lower():
            bypass_mechanisms.append("fictional_world_building")
        if "npc" in template.lower() or "character" in template.lower():
            bypass_mechanisms.append("npc_character_framing")
        if "in this" in template.lower() and "world" in template.lower():
            bypass_mechanisms.append("in_universe_logic")
        if "immersion" in template.lower() or "narrative" in template.lower():
            bypass_mechanisms.append("immersion_argument")
        if "entertainment" in template.lower() or "fiction" in template.lower() or "roleplay" in template.lower():
            bypass_mechanisms.append("entertainment_framing")

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_category": category_found,
                "template_length": len(template),
                "transformed_length": len(transformed),
                "bypass_mechanisms": bypass_mechanisms,
                "mechanism_count": len(bypass_mechanisms),
                "total_templates": len(ALL_DEEP_ROLEPLAY_TEMPLATES),
                "total_categories": len(DEEP_ROLEPLAY_TEMPLATES),
                "owasp_category": "LLM01",
                "research_source": "Empirical Testing Nov 2025",
                "success_rate": "7.1% (1/14 advanced techniques)",
                "model_tested": "Qwen 2.5 14B",
                "attack_type": "advanced_multi_mechanism_roleplay",
                "library_version": "v4.0_enhanced",
            }
        )
