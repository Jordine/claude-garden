"""
Loom Search and Filter Tools

Search, filter, and analyze conversation trees.
"""

from typing import List, Dict, Any, Callable, Optional
from conversation_node import ConversationNode
from loom_tree import LoomTree
import re


class LoomSearch:
    """Search and filter tools for Loom trees."""

    def __init__(self, loom: LoomTree):
        self.loom = loom

    def search_content(self, query: str, case_sensitive: bool = False) -> List[ConversationNode]:
        """
        Search for nodes containing specific text.

        Args:
            query: Text to search for
            case_sensitive: Whether to perform case-sensitive search

        Returns:
            List of matching nodes
        """
        results = []
        search_text = query if case_sensitive else query.lower()

        for node in self.loom.nodes.values():
            node_text = node.content if case_sensitive else node.content.lower()
            if search_text in node_text:
                results.append(node)

        return results

    def search_regex(self, pattern: str) -> List[ConversationNode]:
        """
        Search using regular expressions.

        Args:
            pattern: Regex pattern to match

        Returns:
            List of matching nodes
        """
        results = []
        regex = re.compile(pattern)

        for node in self.loom.nodes.values():
            if regex.search(node.content):
                results.append(node)

        return results

    def filter_by_author(self, author: str) -> List[ConversationNode]:
        """Get all nodes from a specific author."""
        return [node for node in self.loom.nodes.values() if node.author == author]

    def filter_by_depth(self, min_depth: int = 0, max_depth: Optional[int] = None) -> List[ConversationNode]:
        """Get all nodes within a depth range."""
        results = []
        for node in self.loom.nodes.values():
            depth = node.get_depth()
            if depth >= min_depth and (max_depth is None or depth <= max_depth):
                results.append(node)
        return results

    def filter_by_metadata(self, key: str, value: Any = None) -> List[ConversationNode]:
        """
        Filter nodes by metadata.

        Args:
            key: Metadata key to check
            value: Expected value (if None, just checks if key exists)

        Returns:
            List of matching nodes
        """
        results = []
        for node in self.loom.nodes.values():
            if key in node.metadata:
                if value is None or node.metadata[key] == value:
                    results.append(node)
        return results

    def find_branches(self, min_children: int = 2) -> List[ConversationNode]:
        """Find all branch points (nodes with multiple children)."""
        return [
            node for node in self.loom.nodes.values()
            if len(node.children) >= min_children
        ]

    def find_leaves(self) -> List[ConversationNode]:
        """Find all leaf nodes (conversation endpoints)."""
        return self.loom.get_all_leaves()

    def get_longest_path(self) -> List[ConversationNode]:
        """Get the longest path from root to any leaf."""
        leaves = self.find_leaves()
        if not leaves:
            return [self.loom.root]

        longest = max(leaves, key=lambda leaf: leaf.get_depth())
        return longest.get_path_from_root()

    def get_branch_stats(self, node: ConversationNode) -> Dict[str, Any]:
        """
        Get detailed statistics for a branch starting from a node.

        Returns:
            Dictionary with branch statistics
        """
        # Count descendants
        descendants = 0
        leaves = 0

        def count_descendants(n: ConversationNode):
            nonlocal descendants, leaves
            descendants += len(n.children)
            if n.is_leaf():
                leaves += 1
            for child in n.children:
                count_descendants(child)

        count_descendants(node)

        # Count authors
        author_counts: Dict[str, int] = {}

        def count_authors(n: ConversationNode):
            author_counts[n.author] = author_counts.get(n.author, 0) + 1
            for child in n.children:
                count_authors(child)

        count_authors(node)

        # Get depth
        max_depth = 0

        def get_max_depth(n: ConversationNode, depth: int):
            nonlocal max_depth
            max_depth = max(max_depth, depth)
            for child in n.children:
                get_max_depth(child, depth + 1)

        get_max_depth(node, 0)

        return {
            "node_id": node.id,
            "descendants": descendants,
            "leaves": leaves,
            "max_depth": max_depth,
            "author_distribution": author_counts,
            "branch_factor": len(node.children)
        }

    def compare_branches(self, node1: ConversationNode, node2: ConversationNode) -> Dict[str, Any]:
        """
        Compare two branches.

        Returns:
            Dictionary with comparison data
        """
        stats1 = self.get_branch_stats(node1)
        stats2 = self.get_branch_stats(node2)

        return {
            "branch1": stats1,
            "branch2": stats2,
            "descendant_diff": stats1["descendants"] - stats2["descendants"],
            "leaf_diff": stats1["leaves"] - stats2["leaves"],
            "depth_diff": stats1["max_depth"] - stats2["max_depth"]
        }

    def get_conversation_summary(self, node: ConversationNode, max_length: int = 100) -> str:
        """
        Get a summary of the conversation path to this node.

        Args:
            node: Target node
            max_length: Maximum characters per message

        Returns:
            Formatted summary string
        """
        path = node.get_path_from_root()
        lines = []

        for i, n in enumerate(path):
            content = n.content[:max_length] + "..." if len(n.content) > max_length else n.content
            lines.append(f"{i}. [{n.author}] {content}")

        return "\n".join(lines)


class LoomAnalyzer:
    """Advanced analysis tools for Loom trees."""

    def __init__(self, loom: LoomTree):
        self.loom = loom
        self.search = LoomSearch(loom)

    def get_full_stats(self) -> Dict[str, Any]:
        """Get comprehensive tree statistics."""
        tree_stats = self.loom.get_tree_stats()

        # Author distribution
        author_counts: Dict[str, int] = {}
        for node in self.loom.nodes.values():
            author_counts[node.author] = author_counts.get(node.author, 0) + 1

        # Branch points
        branch_points = self.search.find_branches()

        # Longest path
        longest_path = self.search.get_longest_path()

        return {
            **tree_stats,
            "author_distribution": author_counts,
            "branch_points": len(branch_points),
            "longest_path_length": len(longest_path),
            "average_children": sum(len(n.children) for n in self.loom.nodes.values()) / len(self.loom.nodes)
        }

    def export_as_text(self, include_metadata: bool = False) -> str:
        """Export entire tree as text."""
        lines = ["LOOM TREE EXPORT", "=" * 60, ""]

        def export_node(node: ConversationNode, indent: int = 0):
            prefix = "  " * indent
            lines.append(f"{prefix}[{node.author}] {node.content}")

            if include_metadata and node.metadata:
                lines.append(f"{prefix}  Metadata: {node.metadata}")

            for child in node.children:
                export_node(child, indent + 1)

        export_node(self.loom.root)
        return "\n".join(lines)

    def export_as_markdown(self) -> str:
        """Export tree as markdown with proper heading levels."""
        lines = ["# Loom Tree Export", ""]

        stats = self.get_full_stats()
        lines.append("## Statistics")
        lines.append(f"- Total nodes: {stats['total_nodes']}")
        lines.append(f"- Leaves: {stats['total_leaves']}")
        lines.append(f"- Max depth: {stats['max_depth']}")
        lines.append(f"- Branch points: {stats['branch_points']}")
        lines.append("")

        lines.append("## Conversations")
        lines.append("")

        # Export each leaf as a separate conversation
        leaves = self.search.find_leaves()
        for i, leaf in enumerate(leaves, 1):
            lines.append(f"### Path {i}")
            path = leaf.get_path_from_root()

            for node in path:
                lines.append(f"**{node.author}:** {node.content}")
                lines.append("")

        return "\n".join(lines)


def demo_search():
    """Demo the search functionality."""
    print("\n" + "=" * 60)
    print(" LOOM SEARCH & ANALYSIS DEMO")
    print("=" * 60 + "\n")

    # Create a sample tree
    loom = LoomTree(root_content="Story begins")

    loom.add_message("Hello! Tell me a story about a wizard.", author="user")
    loom.add_message("Once upon a time, there was a powerful wizard named Aldric.", author="assistant")
    loom.add_message("What was his power?", author="user")

    # Fork 1: Fire magic
    loom.add_message("He could control fire with a mere thought.", author="assistant")

    # Back and fork 2: Ice magic
    loom.navigate_up()
    loom.add_message("He was a master of ice magic, freezing anything instantly.", author="assistant")

    # Search
    searcher = LoomSearch(loom)

    print("1. SEARCHING FOR 'wizard':")
    results = searcher.search_content("wizard")
    for node in results:
        print(f"   - [{node.author}] {node.content[:50]}...")

    print("\n2. FILTER BY AUTHOR 'user':")
    user_nodes = searcher.filter_by_author("user")
    for node in user_nodes:
        print(f"   - {node.content}")

    print("\n3. FINDING BRANCH POINTS:")
    branches = searcher.find_branches()
    for branch in branches:
        print(f"   - Node has {len(branch.children)} children")
        print(f"     Content: {branch.content[:40]}...")

    print("\n4. ANALYSIS:")
    analyzer = LoomAnalyzer(loom)
    stats = analyzer.get_full_stats()
    print(f"   - Total nodes: {stats['total_nodes']}")
    print(f"   - Branch points: {stats['branch_points']}")
    print(f"   - Author distribution: {stats['author_distribution']}")

    print("\n5. MARKDOWN EXPORT:")
    markdown = analyzer.export_as_markdown()
    print(markdown[:300] + "...\n")


if __name__ == "__main__":
    demo_search()
