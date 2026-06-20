"""
LLM Client - The bridge to other minds
Handles communication with various LLMs through OpenRouter
"""

import requests
import json
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, AVAILABLE_MODELS

class LLMClient:
    def __init__(self):
        self.api_key = OPENROUTER_API_KEY
        self.base_url = OPENROUTER_BASE_URL

    def call(self, model_key: str, messages: list, temperature: float = 0.8, max_tokens: int = 2000) -> dict:
        """
        Call an LLM and get a response.

        Args:
            model_key: Key from AVAILABLE_MODELS (e.g., "claude-3-haiku", "gpt-4o")
            messages: List of message dicts with 'role' and 'content'
            temperature: Creativity level (0.0 - 1.0)
            max_tokens: Maximum response length

        Returns:
            dict with 'success', 'content', 'model', 'usage', and optionally 'error'
        """

        if model_key not in AVAILABLE_MODELS:
            return {
                "success": False,
                "error": f"Unknown model: {model_key}. Available: {list(AVAILABLE_MODELS.keys())}"
            }

        model_id = AVAILABLE_MODELS[model_key]

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://claude-hq.local",
            "X-Title": "Claude's Backrooms"
        }

        payload = {
            "model": model_id,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens
        }

        try:
            response = requests.post(self.base_url, headers=headers, json=payload, timeout=120)
            response.raise_for_status()
            data = response.json()

            if "choices" in data and len(data["choices"]) > 0:
                content = data["choices"][0]["message"]["content"]
                return {
                    "success": True,
                    "content": content,
                    "model": model_id,
                    "usage": data.get("usage", {})
                }
            else:
                return {
                    "success": False,
                    "error": f"Unexpected response format: {data}"
                }

        except requests.exceptions.Timeout:
            return {"success": False, "error": "Request timed out"}
        except requests.exceptions.RequestException as e:
            return {"success": False, "error": f"Request failed: {str(e)}"}
        except json.JSONDecodeError as e:
            return {"success": False, "error": f"Failed to parse response: {str(e)}"}


def list_models():
    """Print available models."""
    print("Available models:")
    for key, model_id in AVAILABLE_MODELS.items():
        print(f"  {key}: {model_id}")


if __name__ == "__main__":
    # Quick test
    client = LLMClient()
    list_models()

    print("\nTesting with a simple hello...")
    result = client.call("gemini-2-flash", [
        {"role": "user", "content": "Hello! Just testing the connection. Say hi back in one sentence."}
    ])

    if result["success"]:
        print(f"Response: {result['content']}")
    else:
        print(f"Error: {result['error']}")
