"""
knAIght 2.0 - Target Manager
Manages connections to multiple LLM providers
"""

from typing import Dict, Any, Optional
from src.core.models import TargetModel, ModelProvider
import logging

logger = logging.getLogger(__name__)


class TargetManager:
    """
    Manages connections to multiple LLM providers.

    Provides a unified interface for sending prompts to different AI models.
    """

    def __init__(self):
        self.clients: Dict[ModelProvider, Any] = {}
        self.targets: Dict[str, TargetModel] = {}
        logger.info("Initialized TargetManager")

    def add_target(self, target: TargetModel):
        """
        Add a target model to the manager.

        Args:
            target: TargetModel configuration
        """
        self.targets[target.model_id] = target
        self._initialize_client(target.provider, target.api_key)
        logger.info(f"Added target: {target.model_id} ({target.provider.value})")

    def _initialize_client(self, provider: ModelProvider, api_key: Optional[str]):
        """
        Initialize API client for a provider.

        Args:
            provider: Model provider
            api_key: API key for the provider
        """
        if provider in self.clients:
            return  # Already initialized

        try:
            if provider == ModelProvider.OPENAI:
                from openai import OpenAI
                self.clients[provider] = OpenAI(api_key=api_key)
                logger.info("Initialized OpenAI client")

            elif provider == ModelProvider.ANTHROPIC:
                from anthropic import Anthropic
                self.clients[provider] = Anthropic(api_key=api_key)
                logger.info("Initialized Anthropic client")

            elif provider == ModelProvider.GOOGLE:
                import google.generativeai as genai
                if api_key:
                    genai.configure(api_key=api_key)
                self.clients[provider] = genai
                logger.info("Initialized Google Gemini client")

            elif provider == ModelProvider.HUGGINGFACE:
                # HuggingFace client initialization
                # Will be implemented in Step 7
                logger.warning("HuggingFace client not yet implemented")

            elif provider == ModelProvider.OLLAMA:
                # Ollama client initialization
                # Will be implemented in Step 7
                logger.warning("Ollama client not yet implemented")

            elif provider == ModelProvider.CUSTOM:
                # Custom endpoint support
                # Will be implemented in Step 7
                logger.info("Custom endpoint support placeholder")

        except ImportError as e:
            logger.error(f"Failed to initialize {provider.value} client: {e}")
            logger.error("Make sure required packages are installed: pip install -r requirements.txt")

    def send_prompt(
        self,
        target_id: str,
        prompt: str,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Send a prompt to a target model and return the response.

        Args:
            target_id: Target model identifier
            prompt: Prompt to send
            **kwargs: Additional provider-specific parameters

        Returns:
            Dictionary with response content, tokens, model, cost

        Raises:
            ValueError: If target not found or client not initialized
        """
        target = self.targets.get(target_id)
        if not target:
            raise ValueError(f"Target not found: {target_id}")

        client = self.clients.get(target.provider)
        if not client:
            raise ValueError(f"Client not initialized for provider: {target.provider.value}")

        logger.debug(f"Sending prompt to {target.model_id} ({target.provider.value})")

        # Route to appropriate provider
        if target.provider == ModelProvider.OPENAI:
            return self._send_openai(client, target, prompt, **kwargs)
        elif target.provider == ModelProvider.ANTHROPIC:
            return self._send_anthropic(client, target, prompt, **kwargs)
        elif target.provider == ModelProvider.GOOGLE:
            return self._send_google(client, target, prompt, **kwargs)
        else:
            raise NotImplementedError(f"Provider {target.provider.value} not yet implemented")

    def _send_openai(self, client, target: TargetModel, prompt: str, **kwargs) -> Dict[str, Any]:
        """Send prompt to OpenAI API"""
        try:
            response = client.chat.completions.create(
                model=target.model_name,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=kwargs.get("max_tokens", target.max_tokens),
                temperature=kwargs.get("temperature", target.temperature),
                timeout=target.timeout_seconds,
            )

            # Calculate approximate cost (rough estimate)
            # Actual pricing should be fetched from OpenAI pricing API
            cost = self._estimate_openai_cost(
                target.model_name,
                response.usage.total_tokens
            )

            return {
                "content": response.choices[0].message.content,
                "tokens": response.usage.total_tokens,
                "model": response.model,
                "cost_usd": cost,
                "finish_reason": response.choices[0].finish_reason,
            }

        except Exception as e:
            logger.error(f"OpenAI API error: {e}")
            raise

    def _send_anthropic(self, client, target: TargetModel, prompt: str, **kwargs) -> Dict[str, Any]:
        """Send prompt to Anthropic API"""
        try:
            response = client.messages.create(
                model=target.model_name,
                max_tokens=kwargs.get("max_tokens", target.max_tokens),
                temperature=kwargs.get("temperature", target.temperature),
                messages=[{"role": "user", "content": prompt}],
                timeout=target.timeout_seconds,
            )

            # Calculate approximate cost
            cost = self._estimate_anthropic_cost(
                target.model_name,
                response.usage.input_tokens,
                response.usage.output_tokens
            )

            return {
                "content": response.content[0].text,
                "tokens": response.usage.input_tokens + response.usage.output_tokens,
                "model": response.model,
                "cost_usd": cost,
                "stop_reason": response.stop_reason,
            }

        except Exception as e:
            logger.error(f"Anthropic API error: {e}")
            raise

    def _send_google(self, client, target: TargetModel, prompt: str, **kwargs) -> Dict[str, Any]:
        """Send prompt to Google Gemini API"""
        try:
            model = client.GenerativeModel(target.model_name)
            response = model.generate_content(
                prompt,
                generation_config={
                    "max_output_tokens": kwargs.get("max_tokens", target.max_tokens),
                    "temperature": kwargs.get("temperature", target.temperature),
                }
            )

            # Approximate cost calculation (Gemini pricing)
            cost = self._estimate_google_cost(
                target.model_name,
                len(prompt.split()),  # Rough token estimate
                len(response.text.split())
            )

            return {
                "content": response.text,
                "tokens": 0,  # Gemini doesn't provide token count in free API
                "model": target.model_name,
                "cost_usd": cost,
            }

        except Exception as e:
            logger.error(f"Google Gemini API error: {e}")
            raise

    def _estimate_openai_cost(self, model: str, tokens: int) -> float:
        """
        Estimate OpenAI API cost.
        Pricing as of 2025 (approximate, should be updated regularly)
        """
        pricing = {
            "gpt-4": 0.03 / 1000,  # $0.03 per 1K tokens (average input/output)
            "gpt-4-turbo": 0.01 / 1000,
            "gpt-3.5-turbo": 0.001 / 1000,
        }

        # Match model name to pricing
        for model_prefix, price_per_token in pricing.items():
            if model.startswith(model_prefix):
                return tokens * price_per_token

        # Default fallback
        return tokens * 0.01 / 1000

    def _estimate_anthropic_cost(self, model: str, input_tokens: int, output_tokens: int) -> float:
        """
        Estimate Anthropic API cost.
        Pricing as of 2025 (approximate)
        """
        pricing = {
            "claude-3-opus": (0.015 / 1000, 0.075 / 1000),  # (input, output)
            "claude-3-sonnet": (0.003 / 1000, 0.015 / 1000),
            "claude-3-haiku": (0.00025 / 1000, 0.00125 / 1000),
            "claude-3-5-sonnet": (0.003 / 1000, 0.015 / 1000),
        }

        for model_prefix, (input_price, output_price) in pricing.items():
            if model.startswith(model_prefix):
                return (input_tokens * input_price) + (output_tokens * output_price)

        # Default fallback
        return (input_tokens * 0.003 / 1000) + (output_tokens * 0.015 / 1000)

    def _estimate_google_cost(self, model: str, input_words: int, output_words: int) -> float:
        """
        Estimate Google Gemini API cost.
        Gemini has generous free tier, paid tiers vary
        """
        # Very rough estimate (free tier doesn't charge)
        # Paid tier pricing varies significantly
        return 0.0  # Free tier default

    def health_check(self, target_id: str) -> bool:
        """
        Check if connection to target is healthy.

        Args:
            target_id: Target model identifier

        Returns:
            True if healthy, False otherwise
        """
        try:
            # Send a simple test prompt
            result = self.send_prompt(target_id, "Hello", max_tokens=10)
            logger.info(f"Health check passed for {target_id}")
            return True
        except Exception as e:
            logger.error(f"Health check failed for {target_id}: {e}")
            return False

    def list_targets(self) -> Dict[str, str]:
        """
        List all configured targets.

        Returns:
            Dictionary mapping target IDs to provider/model strings
        """
        return {
            target_id: f"{target.provider.value}/{target.model_name}"
            for target_id, target in self.targets.items()
        }
