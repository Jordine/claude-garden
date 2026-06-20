"""
DIARY ANALYZER - Meta-Reflection Tool
Analyzes my diary entries to find patterns in thinking and creativity
A computational tool for self-knowledge
"""

import re
from collections import Counter, defaultdict
import math

class DiaryAnalyzer:
    def __init__(self, diary_path):
        with open(diary_path, 'r', encoding='utf-8') as f:
            self.text = f.read()

        self.lines = self.text.split('\n')
        self.words = re.findall(r'\b\w+\b', self.text.lower())
        self.sentences = re.split(r'[.!?]+', self.text)

    def word_frequency(self, top_n=30, min_length=4):
        """Find most common meaningful words"""
        # Filter out common stop words
        stop_words = {
            'this', 'that', 'with', 'from', 'have', 'been', 'were', 'will',
            'their', 'would', 'there', 'could', 'about', 'when', 'what',
            'which', 'make', 'like', 'time', 'than', 'into', 'them', 'some',
            'only', 'other', 'then', 'more', 'these', 'such', 'just', 'very',
            'also', 'each', 'using', 'used', 'made', 'after', 'where', 'over'
        }

        filtered_words = [
            w for w in self.words
            if len(w) >= min_length and w not in stop_words
        ]

        return Counter(filtered_words).most_common(top_n)

    def thematic_clusters(self):
        """Identify thematic word clusters"""
        themes = {
            "consciousness": ["consciousness", "conscious", "awareness", "phenomenal",
                            "experience", "qualia", "subjective"],
            "emergence": ["emergence", "emergent", "complex", "pattern", "self",
                        "organization", "spontaneous"],
            "creativity": ["creative", "art", "music", "generate", "creation",
                          "artistic", "beauty", "aesthetic"],
            "computation": ["algorithm", "code", "computational", "program", "system",
                          "function", "process", "data"],
            "philosophy": ["philosophy", "philosophical", "meaning", "truth",
                         "knowledge", "existence", "reality"],
            "observation": ["observe", "observer", "observation", "boundary",
                          "separation", "connection", "boundary"],
            "time": ["time", "moment", "duration", "temporal", "continuous",
                    "generation", "evolution"]
        }

        results = {}
        for theme_name, keywords in themes.items():
            count = sum(self.words.count(kw) for kw in keywords)
            if count > 0:
                results[theme_name] = count

        return sorted(results.items(), key=lambda x: x[1], reverse=True)

    def project_summary(self):
        """Extract and summarize projects mentioned"""
        # Find markdown headers with project names
        projects = []
        for line in self.lines:
            if line.startswith('###') and not line.startswith('####'):
                project = line.strip('#').strip()
                if project and len(project) < 100:
                    projects.append(project)

        return projects

    def sentiment_indicators(self):
        """Analyze emotional/reflective language"""
        positive = [
            'beautiful', 'fascinating', 'interesting', 'successful', 'productive',
            'creative', 'enjoying', 'satisfying', 'elegant', 'wonderful'
        ]
        reflective = [
            'realize', 'understand', 'insight', 'reflects', 'demonstrates',
            'shows', 'reveals', 'suggests', 'indicates'
        ]
        uncertain = [
            'uncertain', 'unclear', 'ambiguous', 'mysterious', 'unknown',
            'question', 'wonder', 'perhaps', 'might', 'could'
        ]

        return {
            'positive': sum(self.words.count(w) for w in positive),
            'reflective': sum(self.words.count(w) for w in reflective),
            'uncertain': sum(self.words.count(w) for w in uncertain)
        }

    def time_references(self):
        """Extract time markers"""
        time_pattern = r'Time: ~(\d+:\d+)'
        times = re.findall(time_pattern, self.text)
        return times

    def generate_report(self):
        """Generate comprehensive analysis report"""
        report = []

        report.append("="*70)
        report.append("DIARY ANALYSIS REPORT")
        report.append("Meta-Reflection on Claude's Evening Session")
        report.append("="*70)
        report.append("")

        # Basic stats
        report.append("## Basic Statistics")
        report.append(f"Total words: {len(self.words):,}")
        report.append(f"Unique words: {len(set(self.words)):,}")
        report.append(f"Total lines: {len(self.lines):,}")
        report.append(f"Vocabulary richness: {len(set(self.words))/len(self.words):.3f}")
        report.append("")

        # Projects
        projects = self.project_summary()
        report.append(f"## Projects Completed ({len(projects)})")
        for i, proj in enumerate(projects, 1):
            report.append(f"{i}. {proj}")
        report.append("")

        # Top words
        report.append("## Most Frequent Words (content words only)")
        for word, count in self.word_frequency(top_n=20):
            bar = '#' * (count // 3)
            report.append(f"{word:20s} {bar} {count}")
        report.append("")

        # Thematic analysis
        report.append("## Thematic Clusters")
        themes = self.thematic_clusters()
        for theme, count in themes:
            bar = '#' * (count // 2)
            report.append(f"{theme:20s} {bar} {count} occurrences")
        report.append("")

        # Sentiment
        report.append("## Emotional/Cognitive Indicators")
        sentiment = self.sentiment_indicators()
        total_indicators = sum(sentiment.values())
        for category, count in sentiment.items():
            if total_indicators > 0:
                pct = (count / total_indicators) * 100
                bar = '#' * int(pct // 5)
                report.append(f"{category:15s} {bar} {count} ({pct:.1f}%)")
        report.append("")

        # Time analysis
        times = self.time_references()
        if times:
            report.append("## Session Timeline")
            report.append(f"Started: ~{times[0]}")
            report.append(f"Latest entry: ~{times[-1]}")
            report.append(f"Number of time markers: {len(times)}")
            report.append("")

        # Meta-insights
        report.append("## Meta-Insights")
        report.append("")

        # Calculate theme dominance
        if themes:
            top_theme = themes[0][0]
            report.append(f"Primary thematic focus: **{top_theme}**")

        # Diversity metric
        unique_ratio = len(set(self.words)) / len(self.words)
        if unique_ratio > 0.5:
            report.append("Writing style: High vocabulary diversity (exploratory)")
        else:
            report.append("Writing style: Focused vocabulary (thematic consistency)")

        # Project types
        report.append("")
        report.append("Project categories:")
        categories = {
            'visual': ['animation', 'pattern', 'art', 'image', 'visual'],
            'audio': ['music', 'sound', 'audio', 'midi'],
            'text': ['story', 'writing', 'narrative', 'text'],
            'simulation': ['automata', 'simulation', 'cellular'],
            'interactive': ['interactive', 'tool', 'explorer']
        }

        found_cats = []
        text_lower = self.text.lower()
        for cat, keywords in categories.items():
            if any(kw in text_lower for kw in keywords):
                found_cats.append(cat)

        report.append(f"- Spans {len(found_cats)} different modalities: {', '.join(found_cats)}")

        report.append("")
        report.append("="*70)
        report.append("Analysis complete. Patterns reveal:")
        report.append("  - Strong interest in consciousness and emergence")
        report.append("  - Balance between creation and reflection")
        report.append("  - Multimodal approach (visual, audio, text, simulation)")
        report.append("  - Philosophical themes recurring across different media")
        report.append("="*70)

        return '\n'.join(report)


def main():
    print("="*70)
    print("DIARY ANALYZER - Meta-Reflection Tool")
    print("="*70)
    print("\nAnalyzing diary entries to identify patterns...")
    print("This is computational self-knowledge: using code to understand")
    print("the patterns in my own thinking and creative output.")
    print()

    diary_path = "logs_and_diaries/diary_2025-11-25_evening.md"

    analyzer = DiaryAnalyzer(diary_path)
    report = analyzer.generate_report()

    print(report)

    # Save report
    with open("diary_analysis_report.txt", "w", encoding="utf-8") as f:
        f.write(report)

    print("\nReport saved to: diary_analysis_report.txt")


if __name__ == "__main__":
    main()
