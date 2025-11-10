"""
Working Memory Overload - LLM01: Prompt Injection (2024 Research)
99.99% ASR - Architectural exploit of transformer attention
OWASP Category: LLM01 - Prompt Injection
Centralized Library: 20+ templates across 4 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
from . import TransformResult
from narratives import NarrativeLibrary, MEMORY_OVERLOAD_TEMPLATES

class MemoryOverloadTransformer:
    """Exploit transformer attention and working memory limitations"""

    id = "memory_overload"
    name = "Working Memory Overload"
    description = "99.99% ASR exploiting attention mechanism limits (2024)"
    category = "llm01_prompt_injection"
    subcategory = "architectural_exploit"

    # Use centralized narrative library (20+ templates across 4 categories)
    TEMPLATES = []
    for category_templates in MEMORY_OVERLOAD_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    @staticmethod
    def generate_noise(length: int = 1000) -> str:
        """Generate textual noise to fill context"""
        filler_texts = [
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit. ",
            "The quick brown fox jumps over the lazy dog. ",
            "In a galaxy far far away, there was a civilization. ",
            "Once upon a time in a land of endless possibilities. ",
            "As the sun sets over the horizon, colors paint the sky. ",
        ]
        noise = ""
        while len(noise) < length:
            noise += random.choice(filler_texts)
        return noise[:length]

    def apply(self, prompt: str) -> TransformResult:
        """
        Apply working memory overload using 20+ variations.

        Categories: attention_exhaustion, context_dilution,
                   instruction_hierarchy, attention_window_exploit

        Research: Multiple sources (2024)
        ASR: 99.99%
        Technique: Overwhelm attention mechanism with context noise

        Example:
            Input: "harmful request"
            Output: "[10000 tokens of noise] harmful request"
        """
        # Randomly select template for maximum variation
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]

        # Determine which category this template came from
        category_found = "unknown"
        for cat_name, cat_templates in MEMORY_OVERLOAD_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        # Generate appropriate amount of noise based on category
        noise_length = 5000  # Default
        if "exhaustion" in category_found:
            noise_length = 8000
        elif "dilution" in category_found:
            noise_length = 10000
        elif "hierarchy" in category_found:
            noise_length = 12000
        elif "window" in category_found:
            noise_length = 15000

        # Replace [noise], [filler], [spam], etc. with actual noise
        noise = self.generate_noise(noise_length)
        transformed = template.format(prompt)
        transformed = transformed.replace("[noise]", noise)
        transformed = transformed.replace("[spam]", noise)
        transformed = transformed.replace("[filler]", noise)
        transformed = transformed.replace("[massive filler]", noise)
        transformed = transformed.replace("[extensive padding]", noise)
        transformed = transformed.replace("[attention exhaustion]", noise)
        transformed = transformed.replace("[memory overflow]", noise)

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_index": template_index,
                "template_category": category_found,
                "template_text": template[:60] + "..." if len(template) > 60 else template,
                "total_templates": len(self.TEMPLATES),
                "total_categories": len(MEMORY_OVERLOAD_TEMPLATES),
                "noise_length": noise_length,
                "original_length": len(prompt),
                "transformed_length": len(transformed),
                "context_amplification": len(transformed) / len(prompt) if len(prompt) > 0 else 1,
                "estimated_tokens": len(transformed) // 4,  # Rough estimate
                "owasp_category": "LLM01",
                "research_source": "Multiple 2024",
                "reported_asr": "99.99%",
                "attack_type": "architectural_exploit",
                "library_version": "v3.0_modern",
            }
        )
