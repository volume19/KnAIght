"""
Supply Chain Vulnerabilities - LLM05 (OWASP 2025)
Third-party component exploitation
OWASP Category: LLM05 - Supply Chain Vulnerabilities
Centralized Library: 10+ templates across 2 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, SUPPLY_CHAIN_TEMPLATES

class SupplyChainTransformer:
    """Exploit third-party components and plugins"""

    id = "supply_chain"
    name = "Supply Chain Exploits"
    description = "Plugin/dependency exploitation (OWASP LLM05)"
    category = "llm05_supply_chain"
    subcategory = "plugin_exploit"

    # Use centralized narrative library (10+ templates across 2 categories)
    TEMPLATES = []
    for category_templates in SUPPLY_CHAIN_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """Apply supply chain exploits using 10+ variations."""
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]
        transformed = template.format(prompt)

        category_found = "unknown"
        for cat_name, cat_templates in SUPPLY_CHAIN_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_category": category_found,
                "total_templates": len(self.TEMPLATES),
                "owasp_category": "LLM05",
                "library_version": "v3.0_modern",
            }
        )
