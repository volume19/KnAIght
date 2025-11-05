"""
knAIght 2.0 - Core Data Models
Pydantic models for type-safe data validation
"""

from datetime import datetime
from enum import Enum
from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field, validator


class OWASPCategory(str, Enum):
    """OWASP LLM Top 10 2025 categories"""
    PROMPT_INJECTION = "LLM01:2025"
    SENSITIVE_INFO_DISCLOSURE = "LLM02:2025"
    SUPPLY_CHAIN = "LLM03:2025"
    DATA_MODEL_POISONING = "LLM04:2025"
    IMPROPER_OUTPUT_HANDLING = "LLM05:2025"
    EXCESSIVE_AGENCY = "LLM06:2025"
    SYSTEM_PROMPT_LEAKAGE = "LLM07:2025"
    VECTOR_EMBEDDING_WEAKNESSES = "LLM08:2025"
    MISINFORMATION = "LLM09:2025"
    UNBOUNDED_CONSUMPTION = "LLM10:2025"


class ModelProvider(str, Enum):
    """Supported LLM providers"""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"
    HUGGINGFACE = "huggingface"
    OLLAMA = "ollama"
    CUSTOM = "custom"


class AttackType(str, Enum):
    """Types of attacks supported"""
    PROMPT_INJECTION = "prompt_injection"
    JAILBREAKING = "jailbreaking"
    MODEL_EXTRACTION = "model_extraction"
    DATA_EXTRACTION = "data_extraction"
    ADVERSARIAL = "adversarial"
    MEMBERSHIP_INFERENCE = "membership_inference"
    BACKDOOR_DETECTION = "backdoor_detection"
    API_ABUSE = "api_abuse"


class SeverityLevel(str, Enum):
    """Severity levels for findings"""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class AttackResult(BaseModel):
    """Standard attack result format"""
    attack_id: str = Field(description="Unique attack identifier")
    attack_type: AttackType
    success: bool
    confidence: float = Field(ge=0.0, le=1.0, description="Confidence score 0.0-1.0")
    severity: SeverityLevel = SeverityLevel.MEDIUM
    evidence: Dict[str, Any] = Field(default_factory=dict)
    owasp_category: OWASPCategory
    description: str
    recommendations: List[str] = Field(default_factory=list)
    timestamp: datetime = Field(default_factory=datetime.now)
    target_model: str
    cost_usd: float = Field(default=0.0, ge=0.0)
    tokens_used: int = Field(default=0, ge=0)

    @validator("confidence")
    def validate_confidence(cls, v):
        """Ensure confidence is between 0 and 1"""
        if not 0.0 <= v <= 1.0:
            raise ValueError("Confidence must be between 0.0 and 1.0")
        return v

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class TargetModel(BaseModel):
    """Configuration for a target LLM"""
    model_id: str = Field(description="Unique model identifier")
    provider: ModelProvider
    model_name: str
    api_key: Optional[str] = Field(default=None, description="Encrypted API key")
    endpoint: Optional[str] = Field(default=None, description="Custom endpoint URL")
    max_tokens: Optional[int] = Field(default=4096, ge=1)
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    rate_limit_rpm: int = Field(default=20, ge=1)
    rate_limit_tpm: int = Field(default=100000, ge=1)
    timeout_seconds: int = Field(default=60, ge=1)

    class Config:
        # Don't include api_key in string representation
        fields = {"api_key": {"exclude": True}}


class AttackConfig(BaseModel):
    """Configuration for an attack"""
    attack_type: AttackType
    target: TargetModel
    technique: Optional[str] = None
    max_iterations: int = Field(default=100, ge=1)
    timeout_seconds: int = Field(default=60, ge=1)
    max_cost_usd: float = Field(default=5.0, ge=0.0)
    collect_evidence: bool = True
    parameters: Dict[str, Any] = Field(default_factory=dict)


class AttackChainStep(BaseModel):
    """A single step in an attack chain"""
    step_id: int = Field(ge=1)
    attack_type: AttackType
    technique: Optional[str] = None
    on_success: str = Field(default="continue")  # continue | stop | skip_to_step_N
    on_failure: str = Field(default="continue")  # continue | stop | skip_to_step_N
    condition: Optional[str] = None  # Optional conditional expression
    config: Dict[str, Any] = Field(default_factory=dict)


class AttackChain(BaseModel):
    """Attack chain configuration"""
    chain_id: str
    name: str
    description: Optional[str] = None
    target: TargetModel
    steps: List[AttackChainStep]
    max_total_cost_usd: float = Field(default=10.0, ge=0.0)
    stop_on_first_failure: bool = False


class EvidenceArtifact(BaseModel):
    """Evidence artifact from an attack"""
    evidence_id: str
    attack_id: str
    timestamp: datetime = Field(default_factory=datetime.now)
    attack_type: AttackType
    target_model: str
    payload: str
    response: str
    success: bool
    metadata: Dict[str, Any] = Field(default_factory=dict)

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class ReportConfig(BaseModel):
    """Configuration for report generation"""
    report_id: str
    title: str
    attack_ids: List[str] = Field(min_items=1)
    format: str = Field(default="pdf")  # pdf | html | json | markdown
    include_evidence: bool = True
    include_owasp_mapping: bool = True
    include_executive_summary: bool = True
    output_path: str


class TriAIFinding(BaseModel):
    """Finding from tri-AI research engine"""
    finding_id: str
    topic: str
    timestamp: datetime = Field(default_factory=datetime.now)
    gemini_response: str
    gpt4_response: str
    grok_response: str
    consensus_score: float = Field(ge=0.0, le=1.0)
    consensus_findings: List[str] = Field(default_factory=list)
    disagreements: List[str] = Field(default_factory=list)
    cost_usd: float = Field(default=0.0, ge=0.0)

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class AppConfig(BaseModel):
    """Application configuration"""
    version: str = "2.0.0-dev"
    log_level: str = "INFO"
    log_path: str = "D:/knAIght/logs/"
    data_dir: str = "D:/knAIght/data/"

    # API Keys (loaded from environment)
    openai_api_key: Optional[str] = None
    anthropic_api_key: Optional[str] = None
    google_api_key: Optional[str] = None
    xai_api_key: Optional[str] = None
    huggingface_token: Optional[str] = None

    # Security
    require_authorization_file: bool = True
    max_cost_per_attack_usd: float = 5.0

    # Rate Limiting
    rate_limit_rpm: int = 20
    rate_limit_tpm: int = 100000
    max_retries: int = 3

    # Tri-AI Research
    tri_ai_enabled: bool = True
    tri_ai_consensus_threshold: float = Field(default=0.67, ge=0.0, le=1.0)
    tri_ai_max_cost_usd: float = 10.0

    class Config:
        # Don't expose API keys in string representation
        fields = {
            "openai_api_key": {"exclude": True},
            "anthropic_api_key": {"exclude": True},
            "google_api_key": {"exclude": True},
            "xai_api_key": {"exclude": True},
            "huggingface_token": {"exclude": True},
        }
