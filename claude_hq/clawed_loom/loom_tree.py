"""
LoomTree - The conversation multiverse navigator

Manages the tree structure of conversations, providing navigation,
forking, merging, and visualization capabilities.
"""

import json
from typing import Optional, List, Dict, Any
from datetime import datetime
from conversation_node import ConversationNode


class LoomTree:
    """The conversation multiverse tree structure."""

    def __init__(self, root_content: str = "ROOT"):
        """
        Initialize a new Loom tree.

        Args:
            root_content: Content for the root node
        """
        self.root = ConversationNode(
            content=root_content,
            author="system",
            metadata={"is_root": True, "created": datetime.now().isoformat()}
        )
        self.current = self.root
        self.nodes = {self.root.id: self.root}  # Index for quick lookup

    def add_message(self, content: str, author: str = "user", metadata: Optional[Dict[str, Any]] = None) -> ConversationNode:
        """
        Add a new message as a child of the current node.

        Args:
            content: Message text
            author: Author of the message
            metadata: Additional metadata

        Returns:
            The newly created node
        """
        new_node = ConversationNode(
            content=content,
            author=author,
            parent=self.current,
            metadata=metadata or {}
        )
        self.nodes[new_node.id] = new_node
        self.current = new_node
        return new_node

    def fork(self, content: str, author: str = "user", metadata: Optional[Dict[str, Any]] = None) -> ConversationNode:
        """
        Create a new branch from the current node.

        Args:
            content: Content for the new branch
            author: Author of the message
            metadata: Additional metadata

        Returns:
            The newly created fork node
        """
        fork_node = ConversationNode(
            content=content,
            author=author,
            parent=self.current,
            metadata=metadata or {"forked": True}
        )
        self.nodes[fork_node.id] = fork_node
        # Don't automatically move to the fork - let user choose
        return fork_node

    def navigate_to(self, node: ConversationNode) -> bool:
        """
        Navigate to a specific node.

        Args:
            node: The node to navigate to

        Returns:
            True if successful, False otherwise
        """
        if node.id in self.nodes:
            self.current = node
            return True
        return False

    def navigate_to_id(self, node_id: str) -> bool:
        """Navigate to a node by its ID."""
        if node_id in self.nodes:
            self.current = self.nodes[node_id]
            return True
        return False

    def navigate_up(self) -> bool:
        """Navigate to the parent node."""
        if self.current.parent:
            self.current = self.current.parent
            return True
        return False

    def navigate_down(self, child_index: int = 0) -> bool:
        """Navigate to a child node by index."""
        if 0 <= child_index < len(self.current.children):
            self.current = self.current.children[child_index]
            return True
        return False

    def get_siblings(self) -> List[ConversationNode]:
        """Get sibling nodes of the current node."""
        if not self.current.parent:
            return []
        return [child for child in self.current.parent.children if child != self.current]

    def get_current_branch(self) -> List[ConversationNode]:
        """Get the linear conversation from root to current node."""
        return self.current.get_path_from_root()

    def get_all_leaves(self) -> List[ConversationNode]:
        """Get all leaf nodes in the tree."""
        leaves = []

        def find_leaves(node: ConversationNode):
            if node.is_leaf():
                leaves.append(node)
            else:
                for child in node.children:
                    find_leaves(child)

        find_leaves(self.root)
        return leaves

    def get_tree_stats(self) -> Dict[str, Any]:
        """Get statistics about the tree."""
        return {
            "total_nodes": len(self.nodes),
            "total_leaves": len(self.get_all_leaves()),
            "max_depth": max(node.get_depth() for node in self.nodes.values()),
            "current_depth": self.current.get_depth(),
            "root_children": len(self.root.children)
        }

    def visualize_tree(self, node: Optional[ConversationNode] = None, prefix: str = "", is_last: bool = True) -> List[str]:
        """
        Generate ASCII tree visualization.

        Args:
            node: Starting node (defaults to root)
            prefix: Prefix for indentation
            is_last: Whether this is the last child

        Returns:
            List of strings representing the tree
        """
        if node is None:
            node = self.root

        lines = []

        # Current marker (ASCII-only for Windows compatibility)
        marker = "> " if node == self.current else "  "

        # Node representation
        content_preview = node.content[:40] + "..." if len(node.content) > 40 else node.content
        node_str = f"{marker}[{node.author}] {content_preview} ({len(node.children)} children)"

        # Add branch characters (ASCII-only for Windows compatibility)
        branch = "+-- " if is_last else "+-- "
        lines.append(prefix + branch + node_str)

        # Add children
        new_prefix = prefix + ("    " if is_last else "|   ")
        for i, child in enumerate(node.children):
            is_last_child = (i == len(node.children) - 1)
            lines.extend(self.visualize_tree(child, new_prefix, is_last_child))

        return lines

    def print_tree(self):
        """Print the tree visualization."""
        lines = self.visualize_tree()
        for line in lines:
            print(line)

    def print_current_conversation(self):
        """Print the linear conversation from root to current node."""
        conversation = self.current.get_linear_conversation()
        print("\n" + "="*60)
        print("CURRENT BRANCH CONVERSATION")
        print("="*60 + "\n")

        for msg in conversation:
            author_display = msg["author"].upper()
            print(f"{author_display}:")
            print(msg["content"])
            print()

    def merge_branches(self, node1: ConversationNode, node2: ConversationNode, merge_content: str) -> ConversationNode:
        """
        Merge two branches by creating a new node that combines them.

        Args:
            node1: First node to merge
            node2: Second node to merge
            merge_content: Content for the merged node

        Returns:
            The new merged node
        """
        # Find common ancestor
        path1 = set(node1.get_path_from_root())
        path2 = node2.get_path_from_root()

        common_ancestor = None
        for node in path2:
            if node in path1:
                common_ancestor = node

        # Create merge node as child of common ancestor
        merge_node = ConversationNode(
            content=merge_content,
            author="system",
            parent=common_ancestor,
            metadata={
                "merged_from": [node1.id, node2.id],
                "merge_timestamp": datetime.now().isoformat()
            }
        )
        self.nodes[merge_node.id] = merge_node
        return merge_node

    def to_dict(self) -> Dict[str, Any]:
        """Convert the entire tree to a dictionary for serialization."""
        def node_to_dict(node: ConversationNode) -> Dict[str, Any]:
            return {
                **node.to_dict(),
                "children": [node_to_dict(child) for child in node.children]
            }

        return {
            "root": node_to_dict(self.root),
            "current_id": self.current.id,
            "metadata": {
                "created": self.root.metadata.get("created"),
                "stats": self.get_tree_stats()
            }
        }

    def save(self, filename: str):
        """Save the tree to a JSON file."""
        with open(filename, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)
        print(f"Tree saved to {filename}")

    def __repr__(self) -> str:
        stats = self.get_tree_stats()
        return f"<LoomTree: {stats['total_nodes']} nodes, {stats['total_leaves']} leaves, depth {stats['max_depth']}>"
