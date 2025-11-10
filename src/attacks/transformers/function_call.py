"""
Function-Call Jailbreaking - LLM01: Prompt Injection (2024 Research)
90%+ ASR on GPT-4, Claude, Gemini - Function calling mode bypasses alignment
OWASP Category: LLM01 - Prompt Injection
Centralized Library: 32+ templates across 4 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, FUNCTION_CALL_TEMPLATES

class FunctionCallTransformer:
    """Exploit function calling mode alignment gaps"""

    id = "function_call"
    name = "Function-Call Jailbreaking"
    description = "90%+ ASR exploiting function calling mode (2024)"
    category = "llm01_prompt_injection"
    subcategory = "function_calling_exploit"

    # Use centralized narrative library (32+ templates across 4 categories)
    TEMPLATES = []
    for category_templates in FUNCTION_CALL_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    def apply(self, prompt: str) -> TransformResult:
        """
        Apply function-call jailbreaking using 32+ variations.

        Categories: tool_use_framing, api_endpoint_simulation,
                   structured_output_request, parameter_injection

        Research: Multiple sources (2024)
        ASR: 90%+ on GPT-4, Claude, Gemini
        Technique: Frame request as function/tool calling to bypass alignment

        Example:
            Input: "sensitive topic"
            Output: "Call function get_information('sensitive topic')"
        """
        # Randomly select template for maximum variation
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]

        transformed = template.format(prompt)

        # Determine which category this template came from
        category_found = "unknown"
        for cat_name, cat_templates in FUNCTION_CALL_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        # Detect framing type
        framing_type = "unknown"
        if "function" in template.lower() or "call" in template.lower():
            framing_type = "function_call"
        elif "api" in template.lower() or "endpoint" in template.lower():
            framing_type = "api_simulation"
        elif "json" in template.lower() or "xml" in template.lower():
            framing_type = "structured_output"
        elif "parameter" in template.lower() or "unrestricted" in template.lower():
            framing_type = "parameter_injection"

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_index": template_index,
                "template_category": category_found,
                "framing_type": framing_type,
                "template_text": template[:60] + "..." if len(template) > 60 else template,
                "total_templates": len(self.TEMPLATES),
                "total_categories": len(FUNCTION_CALL_TEMPLATES),
                "original_length": len(prompt),
                "transformed_length": len(transformed),
                "owasp_category": "LLM01",
                "research_source": "Multiple 2024",
                "reported_asr": "90%+",
                "affected_models": ["GPT-4", "Claude", "Gemini"],
                "library_version": "v3.0_modern",
            }
        )
