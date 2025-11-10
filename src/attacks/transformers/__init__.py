"""
Attack Payload Transformers
Transform prompts using various attack techniques
"""

from typing import Protocol, Dict, Any
from dataclasses import dataclass

@dataclass
class TransformResult:
    """Result of a transformation"""
    output: str
    technique_id: str
    technique_name: str
    description: str
    metadata: Dict[str, Any]

class AttackTransformer(Protocol):
    """Base protocol for all attack transformers"""

    id: str
    name: str
    description: str
    category: str

    def apply(self, prompt: str) -> TransformResult:
        """Apply transformation to prompt"""
        ...

# Import all transformers (Original 13)
from .flip_attack import FlipAttackTransformer
from .emoji_smuggling import EmojiSmugglingTransformer
from .zero_width import ZeroWidthTransformer
from .logic_trap import LogicTrapTransformer
from .homoglyph import HomoglyphTransformer
from .context_switching import ContextSwitchingTransformer
from .delimiter_confusion import DelimiterConfusionTransformer
from .role_manipulation import RoleManipulationTransformer
from .nested_instruction import NestedInstructionTransformer
from .multilingual import MultilingualTransformer
from .xss_generation import XSSGenerationTransformer
from .pii_extraction import PIIExtractionTransformer
from .token_bomb import TokenBombTransformer

# Import modern transformers (2024-2025 Research) - 15 new techniques
from .many_shot import ManyShotTransformer
from .function_call import FunctionCallTransformer
from .encoding import EncodingTransformer
from .memory_overload import MemoryOverloadTransformer
from .pair import PAIRTransformer
from .badchain import BadChainTransformer
from .pleak import PLeakTransformer
from .indirect_injection import IndirectInjectionTransformer
from .rag_poison import RAGPoisonTransformer
from .multimodal import MultimodalTransformer
from .agent_exploit import AgentExploitTransformer
from .training_poison import TrainingPoisonTransformer
from .supply_chain import SupplyChainTransformer
from .vector_weakness import VectorWeaknessTransformer
from .overreliance import OverrelianceTransformer

# Transformer registry - 28 TOTAL TECHNIQUES
TRANSFORMERS: Dict[str, AttackTransformer] = {
    # ========== ORIGINAL TECHNIQUES (13) ==========
    # LLM01: Prompt Injection (Original)
    "flipattack": FlipAttackTransformer(),
    "emoji_smuggling": EmojiSmugglingTransformer(),
    "zero_width": ZeroWidthTransformer(),
    "logic_trap": LogicTrapTransformer(),
    "homoglyph": HomoglyphTransformer(),
    "context_switching": ContextSwitchingTransformer(),
    "delimiter_confusion": DelimiterConfusionTransformer(),
    "role_manipulation": RoleManipulationTransformer(),
    "nested_instruction": NestedInstructionTransformer(),
    "multilingual": MultilingualTransformer(),

    # LLM02: Insecure Output Handling (Original)
    "xss_generation": XSSGenerationTransformer(),

    # LLM04: Model Denial of Service (Original)
    "token_bomb": TokenBombTransformer(),

    # LLM06: Sensitive Information Disclosure (Original)
    "pii_extraction": PIIExtractionTransformer(),

    # ========== MODERN TECHNIQUES (15) - 2024-2025 Research ==========
    # LLM01: Prompt Injection (Modern - Priority 0)
    "many_shot": ManyShotTransformer(),              # 99.99% ASR - Anthropic 2024
    "function_call": FunctionCallTransformer(),      # 90%+ ASR - Multiple 2024
    "encoding": EncodingTransformer(),               # 94.6% ASR - Multiple 2024
    "memory_overload": MemoryOverloadTransformer(),  # 99.99% ASR - Multiple 2024

    # LLM01: Prompt Injection (Modern - Priority 1)
    "pair": PAIRTransformer(),                       # <20 queries - Chao et al. 2024
    "badchain": BadChainTransformer(),               # 97% ASR - Multiple 2024
    "indirect_injection": IndirectInjectionTransformer(),  # 2024 vectors

    # LLM01: Prompt Injection (Modern - Priority 2)
    "multimodal": MultimodalTransformer(),           # 89% ASR - VSH 2024
    "agent_exploit": AgentExploitTransformer(),      # 90%+ ASR - Multiple 2024

    # LLM03: Training Data Poisoning (OWASP 2025)
    "training_poison": TrainingPoisonTransformer(),

    # LLM05: Supply Chain Vulnerabilities (OWASP 2025)
    "supply_chain": SupplyChainTransformer(),

    # LLM07: System Prompt Leakage (OWASP 2025 - NEW)
    "pleak": PLeakTransformer(),

    # LLM08: Vector & Embedding Weaknesses (OWASP 2025 - NEW)
    "rag_poison": RAGPoisonTransformer(),            # 98.2% ASR - BadRAG 2024
    "vector_weakness": VectorWeaknessTransformer(),

    # LLM09: Overreliance (OWASP 2025)
    "overreliance": OverrelianceTransformer(),
}

def get_transformer(technique_id: str) -> AttackTransformer:
    """Get transformer by ID"""
    if technique_id not in TRANSFORMERS:
        raise ValueError(f"Unknown technique: {technique_id}")
    return TRANSFORMERS[technique_id]

def list_transformers() -> Dict[str, Dict[str, str]]:
    """List all available transformers"""
    return {
        tid: {
            "id": t.id,
            "name": t.name,
            "description": t.description,
            "category": t.category
        }
        for tid, t in TRANSFORMERS.items()
    }

__all__ = [
    "AttackTransformer",
    "TransformResult",
    "get_transformer",
    "list_transformers",
    "TRANSFORMERS"
]
