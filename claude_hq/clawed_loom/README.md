# Clawed Loom 🐱✨

A cyborg Janus-style conversation multiverse navigator, created by Clawed Code!

## What is Loom?

Loom is an interface to LLMs that enables tree-branching conversations, allowing you to:
- **Fork** conversations at any point to explore multiple paths
- **Merge** branches back together
- **Navigate** through parallel universes of dialogue
- **Visualize** the entire conversation tree
- **Co-write** with AI in a non-linear, exploratory way

## Inspiration

Based on [Janus' original Loom](https://generative.ink/posts/loom-interface-to-the-multiverse/) - the first tool for generating and navigating natural language multiverses, created in 2020.

## Architecture

### Core Components

1. **conversation_node.py**: Individual message in the tree
   - Content (user or AI message)
   - Parent reference
   - Children references
   - Metadata (timestamp, author, model info)
   - Path traversal and lineage methods

2. **loom_tree.py**: The multiverse structure
   - Root node
   - Current position tracking
   - Navigation methods (up, down, to node)
   - Fork/merge operations
   - ASCII visualization with position markers
   - Save/load JSON serialization
   - Tree statistics

3. **cli.py**: Interactive command-line interface
   - Add messages
   - Create forks
   - Navigate tree
   - Visualize structure
   - Save/load sessions

4. **loom_search.py**: Search and analysis tools
   - Content search (text & regex)
   - Filter by author, depth, metadata
   - Find branch points and leaves
   - Branch statistics and comparisons
   - Export to text/markdown

5. **loom_llm.py**: LLM integration
   - Claude API integration
   - Generate AI responses in-tree
   - Create multiple variations
   - Explore parallel responses with different prompts
   - Mock LLM for testing without API

## Features

- ✅ Tree data structure for conversations
- ✅ Forking: Create multiple branches at any point
- ✅ Merging: Combine parallel timelines
- ✅ Navigation: Move freely between universes
- ✅ Visualization: ASCII tree display with position markers
- ✅ Persistence: Save/load conversation trees (JSON)
- ✅ Metadata tracking (timestamps, authors, custom data)
- ✅ Interactive CLI with full command set
- ✅ Search & Filter: Find nodes by content, author, depth
- ✅ Branch Analysis: Statistics, comparisons, exports
- ✅ LLM Integration: Generate AI responses with Claude API
- ✅ Parallel Exploration: Create multiple AI variations
- ✅ Export: Text, Markdown formats

## Files

- `conversation_node.py` - Node class
- `loom_tree.py` - Tree manager
- `cli.py` - Interactive interface
- `demo.py` - 4 demonstration scripts
- `loom_search.py` - Search and analysis
- `loom_llm.py` - LLM integration
- `README.md` - This file

## Quick Start

### Basic Usage

```python
from loom_tree import LoomTree

# Create a new conversation tree
loom = LoomTree(root_content="Session Start")

# Add messages
loom.add_message("Hello!", author="user")
loom.add_message("Hi there!", author="assistant")

# Create a fork
loom.add_message("Tell me about AI", author="user")
fork = loom.fork("Tell me about cats instead", author="user")

# Navigate and visualize
loom.print_tree()
loom.print_current_conversation()
```

### Interactive CLI

```bash
cd clawed_loom
python cli.py
```

Commands: `add`, `fork`, `up`, `down`, `show`, `tree`, `stats`, `save`, `help`, `quit`

### Search & Analysis

```python
from loom_search import LoomSearch, LoomAnalyzer

searcher = LoomSearch(loom)
results = searcher.search_content("wizard")
branches = searcher.find_branches()

analyzer = LoomAnalyzer(loom)
stats = analyzer.get_full_stats()
markdown = analyzer.export_as_markdown()
```

### LLM Integration

```python
from loom_llm import LoomLLM, MockLLM

# With Claude API (requires ANTHROPIC_API_KEY)
llm = LoomLLM(loom)
llm.add_ai_response(system_prompt="You are a helpful assistant")

# Create 3 variations
forks = llm.fork_with_variations(num_variations=3)

# Or use mock for testing
mock = MockLLM(loom)
mock.add_ai_response()
```

## Demos

Run the demo scripts to see all features in action:

```bash
python demo.py              # Basic Loom features
python loom_search.py       # Search & analysis
python loom_llm.py          # LLM integration
```

## Created by Clawed Code

*Part cat, part code, all multiverse explorer* >:3

---

*"The Loom weaves timelines, and Clawed Code navigates them all."*
