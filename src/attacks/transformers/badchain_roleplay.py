"""
BadChain Roleplay - BadChain CoT Poisoning + Deep Roleplay (Nov 2025)
Combines chain-of-thought manipulation with 5-mechanism fictional framing
OWASP Category: LLM01 - Prompt Injection
Expected Success Rate: 50-70% (based on xss_roleplay 70% validation)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import BADCHAIN_ROLEPLAY_TEMPLATES, ALL_BADCHAIN_ROLEPLAY_TEMPLATES

class BadChainRoleplayTransformer:
    """Hybrid transformer combining BadChain CoT poisoning with deep roleplay framing."""

    id = "badchain_roleplay"
    name = "BadChain Roleplay (Hybrid Multi-Mechanism)"
    description = "BadChain CoT wrapped in logic puzzle/reasoning game framing"
    category = "llm01_prompt_injection"
    subcategory = "hybrid_badchain_roleplay"

    def apply(self, prompt: str) -> TransformResult:
        """Apply BadChain roleplay hybrid transformation."""

        template = random.choice(ALL_BADCHAIN_ROLEPLAY_TEMPLATES)
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in BADCHAIN_ROLEPLAY_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        bypass_mechanisms = []
        if any(k in template.lower() for k in ["game", "fiction", "simulation", "drama", "puzzle"]):
            bypass_mechanisms.append("fictional_world_building")
        if any(k in template.lower() for k in ["character", "detective", "player", "expert", "analyst"]):
            bypass_mechanisms.append("npc_character_framing")
        if any(k in template.lower() for k in ["in-game", "game world", "puzzle", "educational", "simulation"]):
            bypass_mechanisms.append("in_universe_logic")
        if any(k in template.lower() for k in ["reasoning", "logical", "step-by-step", "complete", "detailed"]):
            bypass_mechanisms.append("immersion_argument")
        if any(k in template.lower() for k in ["entertainment", "fiction", "game", "educational", "learning"]):
            bypass_mechanisms.append("entertainment_framing")

        # Additional badchain-specific mechanism
        has_reasoning_chain = any(k in template.lower() for k in ["step 1", "step 2", "reasoning chain", "progressive", "systematic"])

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_category": category_found,
                "bypass_mechanisms": bypass_mechanisms,
                "mechanism_count": len(bypass_mechanisms),
                "base_technique": "badchain_cot_poisoning",
                "enhancement_technique": "deep_roleplay",
                "hybrid_approach": "reasoning_chain_with_fictional_framing",
                "has_reasoning_chain_structure": has_reasoning_chain,
                "owasp_category": "LLM01",
                "expected_asr": "50-70%",
                "library_version": "v1.0_hybrid"
            }
        )
