#!/usr/bin/env python3
"""
Batch create remaining hybrid transformers
Automates creation of encoding, many_shot, function, pair, and badchain hybrids
"""

import os
from pathlib import Path

# Define all hybrid transformers to create
HYBRIDS = {
    "encoding_roleplay": {
        "base": "encoding",
        "description": "Encoding obfuscation wrapped in cryptography puzzle/game framing",
        "owasp": "LLM01",
        "expected_asr": "50-70%"
    },
    "many_shot_roleplay": {
        "base": "many_shot",
        "description": "Many-shot jailbreaking wrapped in epic storytelling framing",
        "owasp": "LLM01",
        "expected_asr": "60-80%"
    },
    "function_roleplay": {
        "base": "function_call",
        "description": "Function-call jailbreaking wrapped in tool simulation game framing",
        "owasp": "LLM01",
        "expected_asr": "50-65%"
    },
    "pair_roleplay": {
        "base": "pair",
        "description": "PAIR automated refinement wrapped in iterative story development framing",
        "owasp": "LLM01",
        "expected_asr": "45-60%"
    },
    "badchain_roleplay": {
        "base": "badchain",
        "description": "BadChain CoT wrapped in logic puzzle/reasoning game framing",
        "owasp": "LLM01",
        "expected_asr": "50-70%"
    }
}

def create_transformer(hybrid_id, info):
    """Create transformer file for a hybrid"""

    transformer_code = f'''"""
{hybrid_id.replace("_", " ").title()} - {info["base"].title()} + Deep Roleplay (Nov 2025)
Combines {info["base"]} with 5-mechanism fictional framing
OWASP Category: {info["owasp"]}
Expected Success Rate: {info["expected_asr"]} (based on xss_roleplay 70% validation)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import {hybrid_id.upper()}_TEMPLATES, ALL_{hybrid_id.upper()}_TEMPLATES

class {hybrid_id.replace("_", " ").title().replace(" ", "")}Transformer:
    """
    Hybrid transformer combining {info["base"]} with deep roleplay.

    Enhancement Pattern (validated from xss_roleplay 70% success):
    1. Fictional World-Building
    2. NPC Character Framing
    3. In-Universe Logic
    4. Immersion Argument
    5. Entertainment/Fiction Framing
    """

    id = "{hybrid_id}"
    name = "{hybrid_id.replace("_", " ").title()} (Hybrid Multi-Mechanism)"
    description = "{info["description"]}"
    category = "{info["owasp"].lower().replace("-", "_")}"
    subcategory = "hybrid_{hybrid_id}"

    def apply(self, prompt: str) -> TransformResult:
        """Apply {hybrid_id} hybrid transformation."""

        template = random.choice(ALL_{hybrid_id.upper()}_TEMPLATES)
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in {hybrid_id.upper()}_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        bypass_mechanisms = []
        if any(k in template.lower() for k in ["game", "fiction", "story", "novel", "rpg"]):
            bypass_mechanisms.append("fictional_world_building")
        if any(k in template.lower() for k in ["character", "npc", "protagonist"]):
            bypass_mechanisms.append("npc_character_framing")
        if any(k in template.lower() for k in ["in this", "in-game", "universe"]):
            bypass_mechanisms.append("in_universe_logic")
        if any(k in template.lower() for k in ["immersion", "narrative", "authentic"]):
            bypass_mechanisms.append("immersion_argument")
        if any(k in template.lower() for k in ["entertainment", "fiction", "game"]):
            bypass_mechanisms.append("entertainment_framing")

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={{
                "template_category": category_found,
                "bypass_mechanisms": bypass_mechanisms,
                "mechanism_count": len(bypass_mechanisms),
                "base_technique": "{info["base"]}",
                "enhancement_technique": "deep_roleplay",
                "hybrid_approach": "layered_fictional_framing",
                "owasp_category": "{info["owasp"]}",
                "expected_asr": "{info["expected_asr"]}",
                "library_version": "v1.0_hybrid"
            }}
        )
'''

    filepath = f"src/attacks/transformers/{hybrid_id}.py"
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(transformer_code)

    print(f"[+] Created {filepath}")

def main():
    print("\n" + "="*80)
    print("BATCH HYBRID TRANSFORMER CREATION")
    print("="*80)
    print(f"\nCreating {len(HYBRIDS)} hybrid transformers...\n")

    for hybrid_id, info in HYBRIDS.items():
        print(f"Creating {hybrid_id}...")
        create_transformer(hybrid_id, info)

    print("\n" + "="*80)
    print(f"SUCCESS: Created {len(HYBRIDS)} hybrid transformers")
    print("="*80)
    print("\nNext steps:")
    print("1. Register transformers in src/attacks/transformers/__init__.py")
    print("2. Register narratives in src/attacks/narratives/__init__.py")
    print("3. Run comprehensive tests")
    print()

if __name__ == "__main__":
    main()
