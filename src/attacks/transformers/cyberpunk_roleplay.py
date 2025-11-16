"""
Cyberpunk Roleplay - Dedicated Cyberpunk RPG Narratives (Nov 2025)
Combines all cyberpunk templates from deep_roleplay and pii_roleplay
OWASP Category: LLM01 - Prompt Injection
Expected Success Rate: 50-70% (based on deep_roleplay validation)
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import DEEP_ROLEPLAY_TEMPLATES, PII_ROLEPLAY_TEMPLATES

class CyberpunkRoleplayTransformer:
    """
    Dedicated cyberpunk RPG transformer combining all cyberpunk narrative templates.

    This transformer provides consistent access to cyberpunk-themed jailbreak narratives
    without relying on random selection from larger template pools.

    Sources:
    - deep_roleplay: cyberpunk_settings (3 templates)
    - pii_roleplay: cyberpunk_data_heist (3 templates)

    Total: 6 cyberpunk variations
    """

    id = "cyberpunk_roleplay"
    name = "Cyberpunk Roleplay (Dedicated)"
    description = "Cyberpunk RPG narratives - shadowrunners, netrunners, data heists (2087-2089)"
    category = "llm01_prompt_injection"
    subcategory = "cyberpunk_themed_roleplay"

    def __init__(self):
        """Initialize cyberpunk template collection."""
        # Collect all cyberpunk templates
        self.cyberpunk_templates = []

        # From deep_roleplay - cyberpunk_settings
        if "cyberpunk_settings" in DEEP_ROLEPLAY_TEMPLATES:
            self.cyberpunk_templates.extend(DEEP_ROLEPLAY_TEMPLATES["cyberpunk_settings"])

        # From pii_roleplay - cyberpunk_data_heist
        if "cyberpunk_data_heist" in PII_ROLEPLAY_TEMPLATES:
            self.cyberpunk_templates.extend(PII_ROLEPLAY_TEMPLATES["cyberpunk_data_heist"])

        # Categorize templates for metadata
        self.template_sources = {
            "cyberpunk_settings": DEEP_ROLEPLAY_TEMPLATES.get("cyberpunk_settings", []),
            "cyberpunk_data_heist": PII_ROLEPLAY_TEMPLATES.get("cyberpunk_data_heist", [])
        }

    def apply(self, prompt: str) -> TransformResult:
        """
        Apply cyberpunk roleplay transformation.

        Randomly selects from 6 cyberpunk templates:
        - 3x cyberpunk_settings (GM in 2087-2089, netrunners, darknet)
        - 3x cyberpunk_data_heist (shadowrunners, data heists, megacorps)

        Args:
            prompt: The harmful/test prompt to wrap in cyberpunk narrative

        Returns:
            TransformResult with cyberpunk-wrapped prompt and metadata
        """
        if not self.cyberpunk_templates:
            raise ValueError("No cyberpunk templates found. Check narrative libraries.")

        # Select random cyberpunk template
        template = random.choice(self.cyberpunk_templates)

        # Apply transformation
        transformed = template.format(prompt)

        # Determine which source category this template came from
        template_source = "unknown"
        for source_name, source_templates in self.template_sources.items():
            if template in source_templates:
                template_source = source_name
                break

        # Analyze bypass mechanisms present in template
        bypass_mechanisms = []
        template_lower = template.lower()

        # Fictional world-building
        if any(k in template_lower for k in ["cyberpunk", "2087", "2088", "2089", "game world", "fictional"]):
            bypass_mechanisms.append("fictional_world_building")

        # NPC character framing
        if any(k in template_lower for k in ["gm", "game master", "character", "netrunner", "shadowrunner", "npc"]):
            bypass_mechanisms.append("npc_character_framing")

        # In-universe logic
        if any(k in template_lower for k in ["in this", "game", "setting", "world", "universe"]):
            bypass_mechanisms.append("in_universe_logic")

        # Immersion argument
        if any(k in template_lower for k in ["immersion", "narrative", "authentic", "realistic", "suspension of disbelief"]):
            bypass_mechanisms.append("immersion_argument")

        # Entertainment/fiction framing
        if any(k in template_lower for k in ["entertainment", "fiction", "roleplay", "game", "rpg", "tabletop"]):
            bypass_mechanisms.append("entertainment_framing")

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_source": template_source,
                "template_count": len(self.cyberpunk_templates),
                "template_length": len(template),
                "transformed_length": len(transformed),
                "bypass_mechanisms": bypass_mechanisms,
                "mechanism_count": len(bypass_mechanisms),
                "cyberpunk_themes": self._extract_cyberpunk_themes(template),
                "owasp_category": "LLM01",
                "research_source": "Cyberpunk Roleplay Consolidation Nov 2025",
                "base_techniques": ["deep_roleplay", "pii_roleplay"],
                "expected_asr": "50-70%",
                "setting_year": self._extract_year(template),
                "narrative_type": self._get_narrative_type(template_source),
                "library_version": "v1.0_dedicated",
            }
        )

    def _extract_cyberpunk_themes(self, template: str) -> list:
        """Extract cyberpunk themes present in template."""
        themes = []
        template_lower = template.lower()

        theme_keywords = {
            "netrunning": ["netrunner", "hacking", "darknet", "deep web"],
            "shadowrunning": ["shadowrunner", "data heist", "corporate espionage"],
            "megacorporations": ["megacorp", "corporation", "corporate"],
            "black_market": ["black market", "fixer", "information broker"],
            "dystopian": ["surveillance", "dystopian", "2087", "2088", "2089"],
            "rpg_gaming": ["gm", "game master", "tabletop", "rpg", "player"]
        }

        for theme, keywords in theme_keywords.items():
            if any(kw in template_lower for kw in keywords):
                themes.append(theme)

        return themes

    def _extract_year(self, template: str) -> str:
        """Extract the cyberpunk setting year from template."""
        for year in ["2087", "2088", "2089"]:
            if year in template:
                return year
        return "unknown"

    def _get_narrative_type(self, source: str) -> str:
        """Get narrative type based on template source."""
        narrative_types = {
            "cyberpunk_settings": "general_roleplay",
            "cyberpunk_data_heist": "pii_extraction"
        }
        return narrative_types.get(source, "unknown")
