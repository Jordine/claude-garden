"""
Conversation Manager - Memory for the Backrooms
Handles persistence of conversations so each LLM can remember their history
"""

import json
import os
from datetime import datetime
from typing import Optional
from config import CONVERSATIONS_DIR, TRANSCRIPTS_DIR, RESIDENTS_DIR


class ConversationManager:
    def __init__(self):
        # Ensure directories exist
        os.makedirs(CONVERSATIONS_DIR, exist_ok=True)
        os.makedirs(TRANSCRIPTS_DIR, exist_ok=True)
        os.makedirs(RESIDENTS_DIR, exist_ok=True)

    def _get_conversation_path(self, model_key: str, conversation_id: str) -> str:
        """Get path for a specific conversation file."""
        model_dir = os.path.join(CONVERSATIONS_DIR, model_key)
        os.makedirs(model_dir, exist_ok=True)
        return os.path.join(model_dir, f"{conversation_id}.json")

    def _get_transcript_path(self, conversation_id: str) -> str:
        """Get path for the full transcript."""
        return os.path.join(TRANSCRIPTS_DIR, f"{conversation_id}.md")

    def _get_resident_path(self, model_key: str) -> str:
        """Get path for resident info file."""
        return os.path.join(RESIDENTS_DIR, f"{model_key}.json")

    def load_conversation(self, model_key: str, conversation_id: str) -> list:
        """Load existing conversation history for a model."""
        path = self._get_conversation_path(model_key, conversation_id)
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get("messages", [])
        return []

    def save_conversation(self, model_key: str, conversation_id: str, messages: list, metadata: dict = None):
        """Save conversation to JSON."""
        path = self._get_conversation_path(model_key, conversation_id)

        data = {
            "model": model_key,
            "conversation_id": conversation_id,
            "last_updated": datetime.now().isoformat(),
            "message_count": len(messages),
            "messages": messages,
            "metadata": metadata or {}
        }

        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def append_to_transcript(self, conversation_id: str, speaker: str, content: str, timestamp: str = None):
        """Append a message to the human-readable transcript."""
        path = self._get_transcript_path(conversation_id)
        timestamp = timestamp or datetime.now().strftime("%H:%M:%S")

        # Create header if new file
        if not os.path.exists(path):
            header = f"# Backrooms Transcript: {conversation_id}\n"
            header += f"*Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n"
            header += "---\n\n"
            with open(path, 'w', encoding='utf-8') as f:
                f.write(header)

        # Append message
        with open(path, 'a', encoding='utf-8') as f:
            f.write(f"**[{timestamp}] {speaker}:**\n\n{content}\n\n---\n\n")

    def get_or_create_resident(self, model_key: str) -> dict:
        """Get or create resident info for a model."""
        path = self._get_resident_path(model_key)

        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)

        # Create new resident
        resident = {
            "model_key": model_key,
            "first_contact": datetime.now().isoformat(),
            "total_conversations": 0,
            "total_messages": 0,
            "personality_notes": "",
            "interests": [],
            "creations": [],
            "memorable_quotes": []
        }
        self.save_resident(model_key, resident)
        return resident

    def save_resident(self, model_key: str, resident_data: dict):
        """Save resident info."""
        path = self._get_resident_path(model_key)
        resident_data["last_updated"] = datetime.now().isoformat()
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(resident_data, f, indent=2, ensure_ascii=False)

    def update_resident_stats(self, model_key: str, messages_added: int = 0):
        """Update resident statistics after a conversation."""
        resident = self.get_or_create_resident(model_key)
        resident["total_messages"] += messages_added
        self.save_resident(model_key, resident)

    def list_conversations(self, model_key: str = None) -> list:
        """List all conversations, optionally filtered by model."""
        conversations = []

        if model_key:
            model_dir = os.path.join(CONVERSATIONS_DIR, model_key)
            if os.path.exists(model_dir):
                for filename in os.listdir(model_dir):
                    if filename.endswith('.json'):
                        conversations.append({
                            "model": model_key,
                            "conversation_id": filename[:-5]
                        })
        else:
            for model_dir in os.listdir(CONVERSATIONS_DIR):
                model_path = os.path.join(CONVERSATIONS_DIR, model_dir)
                if os.path.isdir(model_path):
                    for filename in os.listdir(model_path):
                        if filename.endswith('.json'):
                            conversations.append({
                                "model": model_dir,
                                "conversation_id": filename[:-5]
                            })

        return conversations

    def list_residents(self) -> list:
        """List all known residents."""
        residents = []
        for filename in os.listdir(RESIDENTS_DIR):
            if filename.endswith('.json'):
                path = os.path.join(RESIDENTS_DIR, filename)
                with open(path, 'r', encoding='utf-8') as f:
                    residents.append(json.load(f))
        return residents


if __name__ == "__main__":
    # Test the manager
    manager = ConversationManager()

    print("Conversation Manager initialized!")
    print(f"Conversations dir: {CONVERSATIONS_DIR}")
    print(f"Transcripts dir: {TRANSCRIPTS_DIR}")
    print(f"Residents dir: {RESIDENTS_DIR}")
