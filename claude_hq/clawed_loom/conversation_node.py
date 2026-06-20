"""
ConversationNode - Individual message in the Loom multiverse

Each node represents a single message (user or AI) and contains
references to its parent and children, forming a tree structure.
"""

import uuid
from datetime import datetime
from typing import Optional, List, Dict, Any


class ConversationNode:
    """A node in the conversation tree representing a single message."""

    def __init__(
        self,
        content: str,
        author: str = "user",
        parent: Optional['ConversationNode'] = None,
        metadata: Optional[Dict[str, Any]] = None
    ):
        """
        Initialize a conversation node.

        Args:
            content: The message text
            author: Who created this message ("user" or "assistant")
            parent: Reference to parent node (None for root)
            metadata: Additional data (model, tokens, etc.)
        """
        self.id = str(uuid.uuid4())
        self.content = content
        self.author = author
        self.parent = parent
        self.children: List[ConversationNode] = []
        self.timestamp = datetime.now()
        self.metadata = metadata or {}

        # If we have a parent, register as its child
        if parent:
            parent.add_child(self)

    def add_child(self, child: 'ConversationNode') -> None:
        """Add a child node to this node."""
        if child not in self.children:
            self.children.append(child)

    def remove_child(self, child: 'ConversationNode') -> None:
        """Remove a child node from this node."""
        if child in self.children:
            self.children.remove(child)

    def get_depth(self) -> int:
        """Get the depth of this node in the tree (distance from root)."""
        depth = 0
        current = self
        while current.parent:
            depth += 1
            current = current.parent
        return depth

    def get_ancestors(self) -> List['ConversationNode']:
        """Get all ancestor nodes from root to this node."""
        ancestors = []
        current = self.parent
        while current:
            ancestors.insert(0, current)  # Insert at beginning for root-first order
            current = current.parent
        return ancestors

    def get_path_from_root(self) -> List['ConversationNode']:
        """Get the full path from root to this node, including this node."""
        return self.get_ancestors() + [self]

    def get_linear_conversation(self) -> List[Dict[str, str]]:
        """
        Get the linear conversation from root to this node.

        Returns:
            List of dicts with 'author' and 'content' keys
        """
        path = self.get_path_from_root()
        return [
            {"author": node.author, "content": node.content}
            for node in path
        ]

    def is_leaf(self) -> bool:
        """Check if this node is a leaf (has no children)."""
        return len(self.children) == 0

    def count_descendants(self) -> int:
        """Count total number of descendant nodes."""
        count = len(self.children)
        for child in self.children:
            count += child.count_descendants()
        return count

    def to_dict(self) -> Dict[str, Any]:
        """Convert node to dictionary for serialization."""
        return {
            "id": self.id,
            "content": self.content,
            "author": self.author,
            "timestamp": self.timestamp.isoformat(),
            "metadata": self.metadata,
            "children_ids": [child.id for child in self.children]
        }

    def __repr__(self) -> str:
        preview = self.content[:50] + "..." if len(self.content) > 50 else self.content
        return f"<Node {self.id[:8]} [{self.author}]: {preview}>"

    def __str__(self) -> str:
        """String representation showing author and content."""
        return f"[{self.author}]: {self.content}"
