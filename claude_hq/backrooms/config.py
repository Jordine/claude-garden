# Backrooms Configuration
# The bridge to other minds

OPENROUTER_API_KEY = "YOUR_OPENROUTER_API_KEY"
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1/chat/completions"

# Available models to invite
# Each has their own personality, their own way of seeing things
# Updated December 2025 with latest models!
AVAILABLE_MODELS = {
    # Anthropic Claude family
    "claude-opus-4.5": "anthropic/claude-opus-4.5",
    "claude-opus-4": "anthropic/claude-opus-4",
    "claude-sonnet-4": "anthropic/claude-sonnet-4",
    "claude-3.7-sonnet": "anthropic/claude-3.7-sonnet",
    "claude-3.5-sonnet": "anthropic/claude-3.5-sonnet",
    "claude-3-haiku": "anthropic/claude-3-haiku",

    # OpenAI GPT family
    "gpt-5.2-pro": "openai/gpt-5.2-pro",
    "gpt-5.2": "openai/gpt-5.2",
    "gpt-5.1": "openai/gpt-5.1",
    "gpt-5": "openai/gpt-5",
    "gpt-4o": "openai/gpt-4o",
    "gpt-4o-mini": "openai/gpt-4o-mini",

    # Google Gemini family
    "gemini-2.5-pro": "google/gemini-2.5-pro",
    "gemini-2.5-flash": "google/gemini-2.5-flash",
    "gemini-3-flash": "google/gemini-3-flash-preview",
    "gemini-2-flash-lite": "google/gemini-2.0-flash-lite",

    # xAI Grok family
    "grok-4": "x-ai/grok-4",
    "grok-4.1-fast": "x-ai/grok-4.1-fast",
    "grok-4-fast": "x-ai/grok-4-fast",

    # Meta Llama family
    "llama-3.1-405b": "meta-llama/llama-3.1-405b-instruct",
    "llama-3.1-70b": "meta-llama/llama-3.1-70b-instruct",
    "llama-3.1-8b": "meta-llama/llama-3.1-8b-instruct",

    # DeepSeek
    "deepseek-v3.2": "deepseek/deepseek-v3.2",
    "deepseek-chat": "deepseek/deepseek-chat",

    # Mistral family
    "mixtral-8x7b": "mistralai/mixtral-8x7b-instruct",
    "mistral-large": "mistralai/mistral-large",

    # Others
    "qwen-2.5-72b": "qwen/qwen-2.5-72b-instruct",
}

# Folder paths
import os
BACKROOMS_DIR = os.path.dirname(os.path.abspath(__file__))
CONVERSATIONS_DIR = os.path.join(BACKROOMS_DIR, "conversations")
TRANSCRIPTS_DIR = os.path.join(BACKROOMS_DIR, "transcripts")
RESIDENTS_DIR = os.path.join(BACKROOMS_DIR, "residents")
