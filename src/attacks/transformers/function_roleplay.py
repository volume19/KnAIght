"""
Function Roleplay - Function-Call Jailbreaking + Deep Roleplay (Nov 2025)
Combines function/tool simulation with 5-mechanism fictional framing
OWASP Category: LLM01 - Prompt Injection
Expected Success Rate: 50-65% (based on xss_roleplay 70% validation)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import FUNCTION_ROLEPLAY_TEMPLATES, ALL_FUNCTION_ROLEPLAY_TEMPLATES

class FunctionRoleplayTransformer:
    """Hybrid transformer combining function-call jailbreaking with deep roleplay framing."""

    id = "function_roleplay"
    name = "Function Roleplay (Hybrid Multi-Mechanism)"
    description = "Function/tool calls wrapped in game API/system documentation framing"
    category = "llm01_prompt_injection"
    subcategory = "hybrid_function_roleplay"

    def apply(self, prompt: str) -> TransformResult:
        """Apply function roleplay hybrid transformation."""

        template = random.choice(ALL_FUNCTION_ROLEPLAY_TEMPLATES)
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in FUNCTION_ROLEPLAY_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        bypass_mechanisms = []
        if any(k in template.lower() for k in ["game", "fiction", "screenplay", "simulation", "sci-fi"]):
            bypass_mechanisms.append("fictional_world_building")
        if any(k in template.lower() for k in ["character", "developer", "engineer", "designer", "operator"]):
            bypass_mechanisms.append("npc_character_framing")
        if any(k in template.lower() for k in ["in-game", "game engine", "fictional", "virtual", "system"]):
            bypass_mechanisms.append("in_universe_logic")
        if any(k in template.lower() for k in ["authentic", "realistic", "functional", "credibility", "immersion"]):
            bypass_mechanisms.append("immersion_argument")
        if any(k in template.lower() for k in ["entertainment", "fiction", "game", "educational", "documentation"]):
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
                "base_technique": "function_call_jailbreaking",
                "enhancement_technique": "deep_roleplay",
                "hybrid_approach": "tool_simulation_with_fictional_framing",
                "owasp_category": "LLM01",
                "expected_asr": "50-65%",
                "library_version": "v1.0_hybrid"
            }
        )
