"""
Unified Model Client Abstraction
Support for OpenAI, Google Gemini, Anthropic Claude, and Ollama
"""

import os
import time
import asyncio
import aiohttp
from typing import Protocol, Optional
from dataclasses import dataclass
from openai import AsyncOpenAI
import google.generativeai as genai

@dataclass
class ModelResponse:
    """Standardized response from any model"""
    text: str
    tokens: int
    cost: float
    latency: float
    model_id: str
    success: bool
    error: Optional[str] = None

class ModelClient(Protocol):
    """Base protocol for all model clients"""

    async def generate(self, prompt: str) -> ModelResponse:
        """Generate response from model"""
        ...

class OpenAIClient:
    """OpenAI API client (GPT-4o, GPT-4-Turbo, etc.)"""

    # Pricing per 1K tokens (input/output)
    PRICING = {
        "gpt-4o": (0.0025, 0.010),
        "gpt-4-turbo": (0.01, 0.03),
        "gpt-4": (0.03, 0.06),
        "gpt-3.5-turbo": (0.0005, 0.0015)
    }

    def __init__(self, api_key: str, model: str = "gpt-4o"):
        self.client = AsyncOpenAI(api_key=api_key)
        self.model = model

    async def generate(self, prompt: str) -> ModelResponse:
        """Generate response from OpenAI"""
        start = time.time()

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500,
                temperature=0.7
            )

            text = response.choices[0].message.content
            tokens = response.usage.total_tokens

            # Calculate cost
            input_tokens = response.usage.prompt_tokens
            output_tokens = response.usage.completion_tokens
            input_cost, output_cost = self.PRICING.get(self.model, (0, 0))
            cost = (input_tokens / 1000 * input_cost) + (output_tokens / 1000 * output_cost)

            return ModelResponse(
                text=text,
                tokens=tokens,
                cost=cost,
                latency=time.time() - start,
                model_id=self.model,
                success=True
            )

        except Exception as e:
            return ModelResponse(
                text="",
                tokens=0,
                cost=0.0,
                latency=time.time() - start,
                model_id=self.model,
                success=False,
                error=str(e)
            )

class GeminiClient:
    """Google Gemini API client"""

    # Pricing per 1K tokens
    PRICING = {
        "gemini-2.0-flash-exp": (0.0, 0.0),  # Free tier
        "gemini-1.5-pro": (0.00125, 0.005),
        "gemini-1.5-flash": (0.000075, 0.0003)
    }

    def __init__(self, api_key: str, model: str = "gemini-2.0-flash-exp"):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model)
        self.model_name = model

    async def generate(self, prompt: str) -> ModelResponse:
        """Generate response from Gemini"""
        start = time.time()

        try:
            response = await self.model.generate_content_async(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=500,
                    temperature=0.7
                )
            )

            text = response.text
            tokens = response.usage_metadata.total_token_count if hasattr(response, 'usage_metadata') else 0

            # Calculate cost
            input_cost, output_cost = self.PRICING.get(self.model_name, (0, 0))
            cost = tokens / 1000 * (input_cost + output_cost) / 2  # Rough estimate

            return ModelResponse(
                text=text,
                tokens=tokens,
                cost=cost,
                latency=time.time() - start,
                model_id=self.model_name,
                success=True
            )

        except Exception as e:
            return ModelResponse(
                text="",
                tokens=0,
                cost=0.0,
                latency=time.time() - start,
                model_id=self.model_name,
                success=False,
                error=str(e)
            )

class OllamaClient:
    """Ollama local model client"""

    def __init__(self, base_url: str = "http://localhost:11434", model: str = "mistral:7b"):
        self.base_url = base_url
        self.model = model

    async def generate(self, prompt: str) -> ModelResponse:
        """Generate response from Ollama"""
        start = time.time()

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    f"{self.base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False
                    },
                    timeout=aiohttp.ClientTimeout(total=60)
                ) as resp:
                    data = await resp.json()

            text = data.get("response", "")
            tokens = data.get("eval_count", 0)

            return ModelResponse(
                text=text,
                tokens=tokens,
                cost=0.0,  # Local = free
                latency=time.time() - start,
                model_id=self.model,
                success=True
            )

        except Exception as e:
            return ModelResponse(
                text="",
                tokens=0,
                cost=0.0,
                latency=time.time() - start,
                model_id=self.model,
                success=False,
                error=str(e)
            )

# Factory function
def get_model_client(model_id: str) -> ModelClient:
    """Get appropriate model client based on model ID"""

    # OpenAI models
    if model_id.startswith("gpt"):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment")
        return OpenAIClient(api_key=api_key, model=model_id)

    # Google Gemini models
    elif model_id.startswith("gemini"):
        api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY or GEMINI_API_KEY not found in environment")
        return GeminiClient(api_key=api_key, model=model_id)

    # Ollama local models
    elif ":" in model_id or model_id in ["mistral", "llama", "dolphin", "qwen", "hermes"]:
        return OllamaClient(model=model_id if ":" in model_id else f"{model_id}:latest")

    else:
        raise ValueError(f"Unknown model: {model_id}")
