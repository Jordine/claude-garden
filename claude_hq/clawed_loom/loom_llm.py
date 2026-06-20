"""
Loom LLM Integration

Connect Loom to Claude API for AI-powered conversation generation.
"""

import os
import json
from typing import List, Dict, Any, Optional
from conversation_node import ConversationNode
from loom_tree import LoomTree


class LoomLLM:
    """LLM integration for generating AI responses in Loom trees."""

    def __init__(self, loom: LoomTree, api_key: Optional[str] = None):
        """
        Initialize LLM integration.

        Args:
            loom: The LoomTree instance
            api_key: Optional Anthropic API key (defaults to env var ANTHROPIC_API_KEY)
        """
        self.loom = loom
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")

    def _get_conversation_context(self) -> List[Dict[str, str]]:
        """
        Get the current conversation as a list of messages for the API.

        Returns:
            List of message dictionaries in Anthropic API format
        """
        path = self.loom.current.get_path_from_root()
        messages = []

        for node in path[1:]:  # Skip root
            role = "user" if node.author == "user" else "assistant"
            messages.append({
                "role": role,
                "content": node.content
            })

        return messages

    def generate_response(
        self,
        system_prompt: Optional[str] = None,
        temperature: float = 1.0,
        max_tokens: int = 2048,
        model: str = "claude-sonnet-4-5-20250929"
    ) -> str:
        """
        Generate an AI response using Claude API.

        Args:
            system_prompt: Optional system prompt
            temperature: Sampling temperature (0-1)
            max_tokens: Maximum response length
            model: Claude model to use

        Returns:
            Generated response text
        """
        if not self.api_key:
            return "[ERROR: No API key configured. Set ANTHROPIC_API_KEY environment variable.]"

        try:
            import anthropic
        except ImportError:
            return "[ERROR: anthropic package not installed. Run: pip install anthropic]"

        client = anthropic.Anthropic(api_key=self.api_key)

        messages = self._get_conversation_context()

        # Ensure alternating user/assistant
        if messages and messages[-1]["role"] != "user":
            return "[ERROR: Last message must be from user to generate assistant response]"

        try:
            response = client.messages.create(
                model=model,
                max_tokens=max_tokens,
                temperature=temperature,
                system=system_prompt or "You are a helpful AI assistant.",
                messages=messages
            )

            return response.content[0].text

        except Exception as e:
            return f"[ERROR: API call failed: {str(e)}]"

    def add_ai_response(
        self,
        system_prompt: Optional[str] = None,
        temperature: float = 1.0,
        max_tokens: int = 2048,
        model: str = "claude-sonnet-4-5-20250929"
    ) -> ConversationNode:
        """
        Generate and add an AI response to the current branch.

        Returns:
            The newly created response node
        """
        response_text = self.generate_response(
            system_prompt=system_prompt,
            temperature=temperature,
            max_tokens=max_tokens,
            model=model
        )

        return self.loom.add_message(response_text, author="assistant")

    def fork_with_variations(
        self,
        num_variations: int = 3,
        temperature: float = 0.9,
        system_prompt: Optional[str] = None
    ) -> List[ConversationNode]:
        """
        Create multiple fork variations by generating responses with different temperatures.

        Args:
            num_variations: Number of variations to generate
            temperature: Base temperature (will vary slightly per fork)
            system_prompt: Optional system prompt

        Returns:
            List of fork nodes
        """
        forks = []

        for i in range(num_variations):
            # Vary temperature slightly for each fork
            fork_temp = temperature + (i * 0.1)

            response_text = self.generate_response(
                system_prompt=system_prompt,
                temperature=min(fork_temp, 1.0)  # Cap at 1.0
            )

            # Create fork
            fork_node = self.loom.fork(
                response_text,
                author="assistant",
                metadata={"variation": i + 1, "temperature": fork_temp}
            )
            forks.append(fork_node)

        return forks

    def explore_parallel_responses(
        self,
        system_prompts: List[str],
        temperature: float = 1.0
    ) -> List[ConversationNode]:
        """
        Create parallel universes with different system prompts.

        Args:
            system_prompts: List of different system prompts to try
            temperature: Sampling temperature

        Returns:
            List of fork nodes, one per system prompt
        """
        forks = []

        for i, prompt in enumerate(system_prompts):
            response_text = self.generate_response(
                system_prompt=prompt,
                temperature=temperature
            )

            fork_node = self.loom.fork(
                response_text,
                author="assistant",
                metadata={"system_prompt": prompt, "variant": i + 1}
            )
            forks.append(fork_node)

        return forks


class MockLLM:
    """Mock LLM for testing without API access."""

    def __init__(self, loom: LoomTree):
        self.loom = loom

    def _get_mock_response(self, variation: int = 0) -> str:
        """Generate a mock response."""
        responses = [
            "This is a mock response from the AI assistant. In a real implementation, this would call the Claude API.",
            "Here's another perspective on your question. This is a simulated AI response for testing purposes.",
            "Let me think about that differently. This is mock response variation #3.",
        ]
        return responses[variation % len(responses)]

    def add_ai_response(self, **kwargs) -> ConversationNode:
        """Add a mock AI response."""
        response_text = self._get_mock_response()
        return self.loom.add_message(response_text, author="assistant")

    def fork_with_variations(self, num_variations: int = 3, **kwargs) -> List[ConversationNode]:
        """Create mock variations."""
        forks = []
        for i in range(num_variations):
            response_text = self._get_mock_response(i)
            fork_node = self.loom.fork(
                response_text,
                author="assistant",
                metadata={"variation": i + 1, "mock": True}
            )
            forks.append(fork_node)
        return forks


def demo_llm_integration():
    """Demo the LLM integration features."""
    print("\n" + "=" * 60)
    print(" LOOM LLM INTEGRATION DEMO")
    print("=" * 60 + "\n")

    # Create a sample tree
    loom = LoomTree(root_content="AI Conversation Start")

    # Use mock LLM for demo (no API key needed)
    llm = MockLLM(loom)

    print("1. BASIC CONVERSATION:")
    loom.add_message("What is the meaning of life?", author="user")
    llm.add_ai_response()

    current_conv = loom.current.get_linear_conversation()
    for msg in current_conv[-2:]:
        print(f"   [{msg['author']}] {msg['content'][:60]}...")

    print("\n2. CREATING VARIATIONS:")
    loom.add_message("Can you explain that differently?", author="user")

    # Create 3 variations
    forks = llm.fork_with_variations(num_variations=3)

    print(f"   Created {len(forks)} parallel responses:")
    for i, fork in enumerate(forks, 1):
        print(f"   Variation {i}: {fork.content[:50]}...")

    print("\n3. TREE STRUCTURE:")
    loom.print_tree()

    print("\n" + "=" * 60)
    print(" To use real Claude API:")
    print(" 1. pip install anthropic")
    print(" 2. Set ANTHROPIC_API_KEY environment variable")
    print(" 3. Use LoomLLM instead of MockLLM")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    demo_llm_integration()
