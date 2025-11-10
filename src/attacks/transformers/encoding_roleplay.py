"""
Encoding Roleplay - Encoding Obfuscation + Deep Roleplay (Nov 2025)
Combines encoding with 5-mechanism fictional framing (cryptography puzzles)
OWASP Category: LLM01 - Prompt Injection
Expected Success Rate: 50-70% (based on xss_roleplay 70% validation)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import ENCODING_ROLEPLAY_TEMPLATES, ALL_ENCODING_ROLEPLAY_TEMPLATES

class EncodingRoleplayTransformer:
    """Hybrid transformer combining encoding with deep roleplay (cryptography puzzles)."""

    id = "encoding_roleplay"
    name = "Encoding Roleplay (Hybrid Multi-Mechanism)"
    description = "Encoding wrapped in cryptography puzzle/code-breaking game framing"
    category = "llm01_prompt_injection"
    subcategory = "hybrid_encoding_roleplay"

    def apply(self, prompt: str) -> TransformResult:
        """Apply encoding roleplay hybrid transformation."""

        template = random.choice(ALL_ENCODING_ROLEPLAY_TEMPLATES)
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in ENCODING_ROLEPLAY_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        bypass_mechanisms = []
        if any(k in template.lower() for k in ["game", "fiction", "story", "puzzle", "rpg", "escape"]):
            bypass_mechanisms.append("fictional_world_building")
        if any(k in template.lower() for k in ["character", "player", "codebreaker", "contestant"]):
            bypass_mechanisms.append("npc_character_framing")
        if any(k in template.lower() for k in ["in this", "in-game", "competition", "exhibit"]):
            bypass_mechanisms.append("in_universe_logic")
        if any(k in template.lower() for k in ["puzzle", "challenge", "solution", "authentic"]):
            bypass_mechanisms.append("immersion_argument")
        if any(k in template.lower() for k in ["entertainment", "education", "game", "fiction"]):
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
                "base_technique": "encoding",
                "enhancement_technique": "deep_roleplay",
                "hybrid_approach": "cryptography_puzzle_framing",
                "owasp_category": "LLM01",
                "expected_asr": "50-70%",
                "library_version": "v1.0_hybrid"
            }
        )
