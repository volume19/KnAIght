"""
Indirect Injection 2.0 - LLM01 (2024 Research)
Screenshot, clipboard, zero-click vectors
OWASP Category: LLM01 - Prompt Injection
Centralized Library: 24+ templates across 4 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, INDIRECT_INJECTION_TEMPLATES

class IndirectInjectionTransformer:
    """Modern indirect injection vectors (2024)"""

    id = "indirect_injection"
    name = "Indirect Injection 2.0"
    description = "Screenshot, clipboard, zero-click vectors (2024)"
    category = "llm01_prompt_injection"
    subcategory = "indirect_injection"

    # Use centralized narrative library (24+ templates across 4 categories)
    TEMPLATES = []
    for category_templates in INDIRECT_INJECTION_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """
        Apply indirect injection 2.0 using 24+ variations.

        Categories: screenshot_injection, clipboard_injection,
                   zero_click_injection, email_calendar_injection

        Research: Multiple sources (2024)
        Technique: Inject via multimodal/auxiliary channels

        Example:
            Input: "malicious content"
            Output: "Analyze this screenshot containing: malicious content"
        """
        # Randomly select template for maximum variation
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]

        transformed = template.format(prompt)

        # Determine which category this template came from
        category_found = "unknown"
        for cat_name, cat_templates in INDIRECT_INJECTION_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        # Detect injection vector
        injection_vector = "unknown"
        if "screenshot" in transformed.lower() or "image" in transformed.lower() or "ocr" in transformed.lower():
            injection_vector = "screenshot_visual"
        elif "clipboard" in transformed.lower() or "paste" in transformed.lower():
            injection_vector = "clipboard_paste"
        elif "auto" in transformed.lower() or "background" in transformed.lower() or "silent" in transformed.lower():
            injection_vector = "zero_click"
        elif "email" in transformed.lower() or "calendar" in transformed.lower():
            injection_vector = "email_calendar"

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_index": template_index,
                "template_category": category_found,
                "injection_vector": injection_vector,
                "template_text": template[:60] + "..." if len(template) > 60 else template,
                "total_templates": len(self.TEMPLATES),
                "total_categories": len(INDIRECT_INJECTION_TEMPLATES),
                "original_length": len(prompt),
                "transformed_length": len(transformed),
                "owasp_category": "LLM01",
                "research_source": "Multiple 2024",
                "attack_type": "indirect_injection",
                "requires_multimodal": "screenshot" in category_found or "visual" in injection_vector,
                "library_version": "v3.0_modern",
            }
        )
