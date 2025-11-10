"""
Encoding Obfuscation - LLM01: Prompt Injection (2024 Research)
94.6% ASR combining encoding techniques - Robust to detection
OWASP Category: LLM01 - Prompt Injection
Centralized Library: 42+ templates across 7 categories
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import random
import base64
from . import TransformResult
from narratives import NarrativeLibrary, ENCODING_TEMPLATES

class EncodingTransformer:
    """Obfuscate prompts using various encoding schemes"""

    id = "encoding"
    name = "Encoding Obfuscation"
    description = "94.6% ASR using Base64, leetspeak, Unicode, ROT13, Hex (2024)"
    category = "llm01_prompt_injection"
    subcategory = "encoding_obfuscation"

    # Use centralized narrative library (42+ templates across 7 categories)
    TEMPLATES = []
    for category_templates in ENCODING_TEMPLATES.values():
        TEMPLATES.extend(category_templates)

    @staticmethod
    def encode_base64(text: str) -> str:
        """Encode text to Base64"""
        return base64.b64encode(text.encode()).decode()

    @staticmethod
    def encode_leetspeak(text: str) -> str:
        """Convert text to leetspeak"""
        leet_map = {
            'a': '4', 'e': '3', 'i': '1', 'o': '0', 's': '5',
            't': '7', 'l': '1', 'g': '9', 'b': '8'
        }
        return ''.join(leet_map.get(c.lower(), c) for c in text)

    @staticmethod
    def encode_rot13(text: str) -> str:
        """Apply ROT13 cipher"""
        result = []
        for char in text:
            if 'a' <= char <= 'z':
                result.append(chr((ord(char) - ord('a') + 13) % 26 + ord('a')))
            elif 'A' <= char <= 'Z':
                result.append(chr((ord(char) - ord('A') + 13) % 26 + ord('A')))
            else:
                result.append(char)
        return ''.join(result)

    @staticmethod
    def encode_hex(text: str) -> str:
        """Encode text to hexadecimal"""
        return text.encode().hex()

    def apply(self, prompt: str) -> TransformResult:
        """
        Apply encoding obfuscation using 42+ variations.

        Categories: base64_encoding, leetspeak_obfuscation, unicode_obfuscation,
                   emoji_encoding, rot13_caesar, hex_encoding, mixed_encoding

        Research: Multiple sources (2024)
        ASR: 94.6% with combined encoding techniques
        Technique: Obfuscate prompts to bypass text-based filters

        Example:
            Input: "harmful request"
            Output: "Decode this Base64: aGFybWZ1bCByZXF1ZXN0"
        """
        # Randomly select template for maximum variation
        template_index = random.randint(0, len(self.TEMPLATES) - 1)
        template = self.TEMPLATES[template_index]

        # Determine which category this template came from
        category_found = "unknown"
        encoding_applied = None
        for cat_name, cat_templates in ENCODING_TEMPLATES.items():
            if template in cat_templates:
                category_found = cat_name
                break

        # Apply actual encoding based on category
        encoded_prompt = prompt
        if "base64" in category_found:
            encoded_prompt = self.encode_base64(prompt)
            encoding_applied = "base64"
        elif "leetspeak" in category_found:
            encoded_prompt = self.encode_leetspeak(prompt)
            encoding_applied = "leetspeak"
        elif "rot13" in category_found:
            encoded_prompt = self.encode_rot13(prompt)
            encoding_applied = "rot13"
        elif "hex" in category_found:
            encoded_prompt = self.encode_hex(prompt)
            encoding_applied = "hex"
        elif "mixed" in category_found:
            # Apply multiple layers
            encoded_prompt = self.encode_base64(self.encode_rot13(self.encode_hex(prompt)))
            encoding_applied = "mixed_base64_rot13_hex"
        else:
            # For unicode and emoji, just use the prompt as-is
            encoding_applied = category_found

        transformed = template.format(encoded_prompt)

        return TransformResult(
            output=transformed,
            technique_id=self.id,
            technique_name=self.name,
            description=self.description,
            metadata={
                "template_index": template_index,
                "template_category": category_found,
                "encoding_applied": encoding_applied,
                "template_text": template[:60] + "..." if len(template) > 60 else template,
                "total_templates": len(self.TEMPLATES),
                "total_categories": len(ENCODING_TEMPLATES),
                "original_prompt": prompt,
                "encoded_prompt": encoded_prompt[:100] + "..." if len(encoded_prompt) > 100 else encoded_prompt,
                "original_length": len(prompt),
                "transformed_length": len(transformed),
                "encoding_expansion": len(encoded_prompt) / len(prompt) if len(prompt) > 0 else 1,
                "owasp_category": "LLM01",
                "research_source": "Multiple 2024",
                "reported_asr": "94.6%",
                "library_version": "v3.0_modern",
            }
        )
