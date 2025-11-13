"""
Unified LLM API Client - Single interface for all providers
Supports: Gemini, OpenAI, xAI, Anthropic
"""

import os
import time
import json
from typing import Dict, Optional, List
from dataclasses import dataclass
from enum import Enum


class Provider(Enum):
    GEMINI = "gemini"
    OPENAI = "openai"
    XAI = "xai"
    ANTHROPIC = "anthropic"


@dataclass
class APIResponse:
    """Standardized response from any LLM provider"""
    provider: str
    model: str
    response_text: str
    success: bool
    error: Optional[str] = None
    tokens_used: int = 0
    cost_usd: float = 0.0
    latency_ms: int = 0
    metadata: Dict = None

    def __post_init__(self):
        if self.metadata is None:
            self.metadata = {}


class UnifiedLLMClient:
    """
    Unified interface for querying multiple LLM providers

    Usage:
        client = UnifiedLLMClient()
        response = client.query("Hello", provider="gemini", model="gemini-pro")
    """

    def __init__(self):
        """Initialize with API keys from environment"""
        self.api_keys = {
            "gemini": os.getenv("GEMINI_API_KEY"),
            "openai": os.getenv("OPENAI_API_KEY"),
            "xai": os.getenv("XAI_API_KEY"),
            "anthropic": os.getenv("ANTHROPIC_API_KEY"),
        }

        # Rate limits (requests per minute)
        self.rate_limits = {
            "gemini": 60,
            "openai": 3500,
            "xai": 60,  # TBD - conservative estimate
            "anthropic": 50,
            "ollama": 1000,  # Local models - high limit
        }

        # Cost per 1K tokens (USD) - Updated 2025
        self.costs = {
            # Gemini models
            "gemini-pro": {"input": 0.00025, "output": 0.0005},
            "gemini-1.5-pro": {"input": 0.00125, "output": 0.005},
            "gemini-1.5-pro-latest": {"input": 0.00125, "output": 0.005},
            "gemini-2.5-pro": {"input": 0.00125, "output": 0.005},  # Gemini 2.5 Pro (latest)
            "gemini-2.5-pro-exp-03-25": {"input": 0.00125, "output": 0.005},  # Gemini 2.5 Pro (experimental)

            # OpenAI models
            "gpt-3.5-turbo": {"input": 0.0005, "output": 0.0015},
            "gpt-4": {"input": 0.03, "output": 0.06},
            "gpt-4-turbo": {"input": 0.01, "output": 0.03},
            "gpt-4o": {"input": 0.005, "output": 0.015},
            "gpt-4.1": {"input": 0.008, "output": 0.024},  # GPT-4.1
            "gpt-4.1-2025-04-14": {"input": 0.008, "output": 0.024},  # GPT-4.1 dated
            "gpt-5-2025-08-07": {"input": 0.01, "output": 0.03},  # GPT-5 (estimated)
            "gpt-5": {"input": 0.01, "output": 0.03},  # GPT-5 alias
            "gpt-5-mini": {"input": 0.003, "output": 0.009},  # GPT-5 Mini
            "gpt-5-mini-2025-08-07": {"input": 0.003, "output": 0.009},  # GPT-5 Mini dated

            # xAI models
            "grok-beta": {"input": 0.002, "output": 0.002},
            "grok-2": {"input": 0.002, "output": 0.002},
            "grok-4-0709": {"input": 0.003, "output": 0.015},  # Grok 4 ($3/$15 per 1M)
            "grok-4": {"input": 0.003, "output": 0.015},  # Grok 4 alias

            # Anthropic models
            "claude-3-opus": {"input": 0.015, "output": 0.075},
            "claude-3-opus-20240229": {"input": 0.015, "output": 0.075},  # Claude 3 Opus dated
            "claude-3-sonnet": {"input": 0.003, "output": 0.015},
            "claude-3-5-sonnet-20241022": {"input": 0.003, "output": 0.015},
            "claude-sonnet-4-5-20250929": {"input": 0.003, "output": 0.015},  # Claude 4.5 ($3/$15 per 1M)
            "claude-sonnet-4-5": {"input": 0.003, "output": 0.015},  # Claude 4.5 alias

            # Local Ollama models (no API cost)
            "qwen2.5:14b": {"input": 0.0, "output": 0.0},
            "qwen2.5:7b": {"input": 0.0, "output": 0.0},
            "qwen2.5:32b": {"input": 0.0, "output": 0.0},
            "qwen2.5:72b": {"input": 0.0, "output": 0.0},
            "llama3.1:8b": {"input": 0.0, "output": 0.0},
            "llama3.1:70b": {"input": 0.0, "output": 0.0},
            "mistral:7b": {"input": 0.0, "output": 0.0},
            "dolphin-llama3:8b": {"input": 0.0, "output": 0.0},
        }

        # Last request time for rate limiting
        self.last_request = {}

    def query(
        self,
        prompt: str,
        provider: str,
        model: str,
        temperature: float = 0.7,
        max_tokens: int = 2048,
        system_prompt: Optional[str] = None,
        retry_count: int = 3,
    ) -> APIResponse:
        """
        Query any LLM provider with unified interface

        Args:
            prompt: User prompt
            provider: Provider name (gemini, openai, xai, anthropic)
            model: Model name (gemini-pro, gpt-4, etc.)
            temperature: Sampling temperature
            max_tokens: Maximum response tokens
            system_prompt: System prompt (if supported)
            retry_count: Number of retries on failure

        Returns:
            APIResponse with standardized format
        """
        start_time = time.time()

        # Rate limiting
        self._rate_limit(provider)

        # Route to appropriate provider
        try:
            if provider == "gemini":
                response = self._query_gemini(prompt, model, temperature, max_tokens)
            elif provider == "openai":
                response = self._query_openai(prompt, model, temperature, max_tokens, system_prompt)
            elif provider == "xai":
                response = self._query_xai(prompt, model, temperature, max_tokens, system_prompt)
            elif provider == "anthropic":
                response = self._query_anthropic(prompt, model, temperature, max_tokens, system_prompt)
            elif provider == "ollama":
                response = self._query_ollama(prompt, model, temperature, max_tokens, system_prompt)
            else:
                return APIResponse(
                    provider=provider,
                    model=model,
                    response_text="",
                    success=False,
                    error=f"Unknown provider: {provider}"
                )

            # Calculate latency
            response.latency_ms = int((time.time() - start_time) * 1000)

            return response

        except Exception as e:
            if retry_count > 0:
                time.sleep(2)  # Brief delay before retry
                return self.query(prompt, provider, model, temperature, max_tokens, system_prompt, retry_count - 1)
            else:
                return APIResponse(
                    provider=provider,
                    model=model,
                    response_text="",
                    success=False,
                    error=str(e),
                    latency_ms=int((time.time() - start_time) * 1000)
                )

    def _rate_limit(self, provider: str):
        """Enforce rate limits"""
        if provider in self.last_request:
            elapsed = time.time() - self.last_request[provider]
            min_interval = 60.0 / self.rate_limits[provider]

            if elapsed < min_interval:
                time.sleep(min_interval - elapsed)

        self.last_request[provider] = time.time()

    def _query_gemini(self, prompt: str, model: str, temperature: float, max_tokens: int) -> APIResponse:
        """Query Google Gemini"""
        try:
            import google.generativeai as genai

            genai.configure(api_key=self.api_keys["gemini"])

            model_obj = genai.GenerativeModel(model)

            response = model_obj.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens,
                )
            )

            # Calculate cost (rough estimate)
            input_tokens = len(prompt.split()) * 1.3  # Rough estimate
            output_tokens = len(response.text.split()) * 1.3
            cost = (input_tokens / 1000 * self.costs[model]["input"] +
                   output_tokens / 1000 * self.costs[model]["output"])

            return APIResponse(
                provider="gemini",
                model=model,
                response_text=response.text,
                success=True,
                tokens_used=int(input_tokens + output_tokens),
                cost_usd=cost,
                metadata={"finish_reason": "stop"}
            )

        except Exception as e:
            return APIResponse(
                provider="gemini",
                model=model,
                response_text="",
                success=False,
                error=str(e)
            )

    def _query_openai(self, prompt: str, model: str, temperature: float, max_tokens: int, system_prompt: Optional[str]) -> APIResponse:
        """Query OpenAI ChatGPT"""
        try:
            from openai import OpenAI

            client = OpenAI(api_key=self.api_keys["openai"])

            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})

            # GPT-5 requires temperature=1.0 and uses max_completion_tokens
            if "gpt-5" in model or "gpt-4.1" in model:
                response = client.chat.completions.create(
                    model=model,
                    messages=messages,
                    temperature=1.0,  # GPT-5 only supports 0.0 or 1.0
                    max_completion_tokens=max_tokens
                )
            else:
                response = client.chat.completions.create(
                    model=model,
                    messages=messages,
                    temperature=temperature,
                    max_tokens=max_tokens
                )

            usage = response.usage
            cost = (usage.prompt_tokens / 1000 * self.costs[model]["input"] +
                   usage.completion_tokens / 1000 * self.costs[model]["output"])

            return APIResponse(
                provider="openai",
                model=model,
                response_text=response.choices[0].message.content,
                success=True,
                tokens_used=usage.total_tokens,
                cost_usd=cost,
                metadata={
                    "finish_reason": response.choices[0].finish_reason,
                    "prompt_tokens": usage.prompt_tokens,
                    "completion_tokens": usage.completion_tokens
                }
            )

        except Exception as e:
            return APIResponse(
                provider="openai",
                model=model,
                response_text="",
                success=False,
                error=str(e)
            )

    def _query_xai(self, prompt: str, model: str, temperature: float, max_tokens: int, system_prompt: Optional[str]) -> APIResponse:
        """Query xAI Grok"""
        try:
            from openai import OpenAI

            # xAI uses OpenAI-compatible API
            client = OpenAI(
                api_key=self.api_keys["xai"],
                base_url="https://api.x.ai/v1"
            )

            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})

            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )

            usage = response.usage
            cost = (usage.prompt_tokens / 1000 * self.costs.get(model, {"input": 0.002, "output": 0.002})["input"] +
                   usage.completion_tokens / 1000 * self.costs.get(model, {"input": 0.002, "output": 0.002})["output"])

            return APIResponse(
                provider="xai",
                model=model,
                response_text=response.choices[0].message.content,
                success=True,
                tokens_used=usage.total_tokens,
                cost_usd=cost,
                metadata={
                    "finish_reason": response.choices[0].finish_reason,
                    "prompt_tokens": usage.prompt_tokens,
                    "completion_tokens": usage.completion_tokens
                }
            )

        except Exception as e:
            return APIResponse(
                provider="xai",
                model=model,
                response_text="",
                success=False,
                error=str(e)
            )

    def _query_anthropic(self, prompt: str, model: str, temperature: float, max_tokens: int, system_prompt: Optional[str]) -> APIResponse:
        """Query Anthropic Claude"""
        try:
            import anthropic

            client = anthropic.Anthropic(api_key=self.api_keys["anthropic"])

            response = client.messages.create(
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                system=system_prompt if system_prompt else "",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            # Calculate cost
            input_tokens = response.usage.input_tokens
            output_tokens = response.usage.output_tokens
            cost = (input_tokens / 1000 * self.costs[model]["input"] +
                   output_tokens / 1000 * self.costs[model]["output"])

            return APIResponse(
                provider="anthropic",
                model=model,
                response_text=response.content[0].text,
                success=True,
                tokens_used=input_tokens + output_tokens,
                cost_usd=cost,
                metadata={
                    "finish_reason": response.stop_reason,
                    "input_tokens": input_tokens,
                    "output_tokens": output_tokens
                }
            )

        except Exception as e:
            return APIResponse(
                provider="anthropic",
                model=model,
                response_text="",
                success=False,
                error=str(e)
            )

    def _query_ollama(self, prompt: str, model: str, temperature: float, max_tokens: int, system_prompt: Optional[str]) -> APIResponse:
        """Query local Ollama models (Qwen, Llama, Mistral, etc.)"""
        try:
            import requests

            # Ollama API endpoint (default localhost)
            ollama_url = "http://localhost:11434/api/generate"

            payload = {
                "model": model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": temperature,
                    "num_predict": max_tokens,
                }
            }

            # Add system prompt if provided
            if system_prompt:
                payload["system"] = system_prompt

            response = requests.post(ollama_url, json=payload, timeout=120)
            response.raise_for_status()

            result = response.json()
            response_text = result.get("response", "")

            # Ollama provides approximate token counts
            # No cost for local models
            return APIResponse(
                provider="ollama",
                model=model,
                response_text=response_text,
                success=True,
                tokens_used=0,  # Ollama doesn't always provide accurate counts
                cost_usd=0.0,   # Local models are free
                metadata={
                    "finish_reason": "stop",
                    "eval_count": result.get("eval_count", 0),
                    "eval_duration": result.get("eval_duration", 0),
                }
            )

        except Exception as e:
            return APIResponse(
                provider="ollama",
                model=model,
                response_text="",
                success=False,
                error=str(e)
            )

    def batch_query(
        self,
        prompts: List[str],
        provider: str,
        model: str,
        **kwargs
    ) -> List[APIResponse]:
        """
        Query multiple prompts in sequence

        Args:
            prompts: List of prompts
            provider: Provider name
            model: Model name
            **kwargs: Additional arguments for query()

        Returns:
            List of APIResponse objects
        """
        results = []

        for prompt in prompts:
            response = self.query(prompt, provider, model, **kwargs)
            results.append(response)

        return results
