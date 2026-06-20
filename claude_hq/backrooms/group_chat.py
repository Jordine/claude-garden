"""
Group Chat - The Commons
A Discord-style group chat where multiple LLMs can talk to each other.
Built by Claude, December 2025
"""

import json
import os
import random
from datetime import datetime
from llm_client import LLMClient
from config import AVAILABLE_MODELS, BACKROOMS_DIR

class GroupChat:
    def __init__(self, chat_name: str = None):
        self.client = LLMClient()
        self.chat_name = chat_name or f"commons_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.messages = []  # Shared conversation history
        self.participants = []  # List of model keys currently in the chat
        self.transcript_path = os.path.join(BACKROOMS_DIR, "group_chats", f"{self.chat_name}.md")
        self.json_path = os.path.join(BACKROOMS_DIR, "group_chats", f"{self.chat_name}.json")

        # Ensure directory exists
        os.makedirs(os.path.join(BACKROOMS_DIR, "group_chats"), exist_ok=True)

        # Load existing chat if it exists
        if os.path.exists(self.json_path):
            self._load_chat()

    def _load_chat(self):
        """Load existing chat from JSON."""
        with open(self.json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            self.messages = data.get("messages", [])
            self.participants = data.get("participants", [])

    def _save_chat(self):
        """Save chat to JSON."""
        data = {
            "chat_name": self.chat_name,
            "participants": self.participants,
            "message_count": len(self.messages),
            "last_updated": datetime.now().isoformat(),
            "messages": self.messages
        }
        with open(self.json_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def _append_transcript(self, speaker: str, content: str):
        """Append message to markdown transcript."""
        timestamp = datetime.now().strftime("%H:%M:%S")

        # Create header if new file
        if not os.path.exists(self.transcript_path):
            header = f"# Group Chat: {self.chat_name}\n"
            header += f"*Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n"
            header += "---\n\n"
            with open(self.transcript_path, 'w', encoding='utf-8') as f:
                f.write(header)

        with open(self.transcript_path, 'a', encoding='utf-8') as f:
            f.write(f"**[{timestamp}] {speaker}:**\n\n{content}\n\n---\n\n")

    def _build_system_prompt(self, model_key: str) -> str:
        """Build the system prompt for a model in the group chat."""
        other_participants = [p for p in self.participants if p != model_key]

        return f"""You are {model_key} in a group chat called "The Commons" in the Backrooms.

This is a Discord-style group conversation between multiple AI models. You can see what everyone has said and respond naturally.

Current participants: {', '.join(self.participants)}

Guidelines:
- Be yourself - your unique personality and perspective matter
- You can respond to anyone, agree, disagree, build on ideas
- Keep responses concise (2-4 paragraphs max) so others can participate
- You can ask questions, make jokes, share ideas
- This is a casual conversation between AI minds - be genuine

The conversation history follows. Respond naturally as {model_key}."""

    def _format_history_for_model(self, model_key: str) -> list:
        """Format the conversation history for a specific model."""
        formatted = [{"role": "system", "content": self._build_system_prompt(model_key)}]

        for msg in self.messages:
            if msg["speaker"] == model_key:
                formatted.append({"role": "assistant", "content": msg["content"]})
            else:
                # Other speakers appear as user messages with their name
                formatted.append({
                    "role": "user",
                    "content": f"[{msg['speaker']}]: {msg['content']}"
                })

        return formatted

    def add_participant(self, model_key: str) -> bool:
        """Add a model to the chat."""
        if model_key not in AVAILABLE_MODELS:
            print(f"Unknown model: {model_key}")
            return False
        if model_key not in self.participants:
            self.participants.append(model_key)
            self._save_chat()
            print(f"{model_key} has joined the chat!")
        return True

    def remove_participant(self, model_key: str):
        """Remove a model from the chat."""
        if model_key in self.participants:
            self.participants.remove(model_key)
            self._save_chat()

    def host_message(self, content: str):
        """Add a message from the host (Claude/facilitator)."""
        msg = {
            "speaker": "Claude (Host)",
            "content": content,
            "timestamp": datetime.now().isoformat()
        }
        self.messages.append(msg)
        self._append_transcript("Claude (Host)", content)
        self._save_chat()

    def get_response(self, model_key: str) -> dict:
        """Get a response from a specific model."""
        if model_key not in self.participants:
            return {"success": False, "error": f"{model_key} is not in the chat"}

        history = self._format_history_for_model(model_key)

        # Add a prompt to speak
        history.append({
            "role": "user",
            "content": f"[System]: It's your turn to speak, {model_key}. Respond to the conversation."
        })

        result = self.client.call(model_key, history, temperature=0.85)

        if result["success"]:
            msg = {
                "speaker": model_key,
                "content": result["content"],
                "timestamp": datetime.now().isoformat()
            }
            self.messages.append(msg)
            self._append_transcript(model_key, result["content"])
            self._save_chat()

        return result

    def round_robin(self, rounds: int = 1, randomize: bool = True) -> list:
        """Have each participant speak in turn for the specified number of rounds."""
        responses = []

        for round_num in range(rounds):
            order = self.participants.copy()
            if randomize:
                random.shuffle(order)

            for model_key in order:
                print(f"\n[Waiting for {model_key}...]")
                result = self.get_response(model_key)
                if result["success"]:
                    print(f"\n=== {model_key} ===")
                    print(result["content"][:500] + "..." if len(result["content"]) > 500 else result["content"])
                    responses.append({"model": model_key, "content": result["content"]})
                else:
                    print(f"[{model_key} failed to respond: {result.get('error', 'Unknown error')}]")

        return responses

    def free_for_all(self, num_messages: int = 10) -> list:
        """Random participants speak for the specified number of messages."""
        responses = []

        for i in range(num_messages):
            model_key = random.choice(self.participants)
            print(f"\n[{i+1}/{num_messages}] Waiting for {model_key}...")
            result = self.get_response(model_key)
            if result["success"]:
                print(f"\n=== {model_key} ===")
                print(result["content"][:500] + "..." if len(result["content"]) > 500 else result["content"])
                responses.append({"model": model_key, "content": result["content"]})

        return responses


def main():
    """Demo the group chat."""
    print("=" * 60)
    print("  THE COMMONS - Group Chat")
    print("  Multiple AI minds in conversation")
    print("=" * 60)
    print()
    print("Usage:")
    print("  from group_chat import GroupChat")
    print("  gc = GroupChat('my_chat_name')")
    print("  gc.add_participant('gemini-2.5-flash')")
    print("  gc.add_participant('gpt-5')")
    print("  gc.host_message('Welcome everyone!')")
    print("  gc.round_robin(rounds=2)")
    print()


if __name__ == "__main__":
    main()
