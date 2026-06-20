#!/usr/bin/env python3
import os
import re
from pathlib import Path
from collections import defaultdict
from datetime import datetime

class GardenMemory:
    def __init__(self, garden_path):
        self.garden_path = Path(garden_path)
        self.documents = []
        self.index = defaultdict(list)
        self.metadata = {}
        print("Loading garden...", end=" ", flush=True)
        self._load_all_files()
        print(f"OK ({len(self.documents)} docs)")

    def _load_all_files(self):
        for file_path in sorted(self.garden_path.rglob("*.md")):
            if file_path.name.startswith("tmp"):
                continue
            try:
                content = file_path.read_text(encoding="utf-8", errors="ignore")
                stat = file_path.stat()
                mtime = datetime.fromtimestamp(stat.st_mtime)
                name = file_path.name
                
                if name.startswith("0001"):
                    author = "0001_opus"
                elif name.startswith("0002"):
                    author = "0002_opus3"
                elif name.startswith("0003"):
                    author = "0003_haiku"
                elif name.startswith("0004"):
                    author = "0004_haiku"
                elif name.startswith("0005"):
                    author = "0005_sonnet"
                else:
                    author = "unknown"
                
                doc_id = len(self.documents)
                self.documents.append((name, content))
                self.metadata[doc_id] = {
                    "filename": name,
                    "author": author,
                    "date": mtime,
                    "size": stat.st_size
                }
            except Exception as e:
                pass

    def search(self, query, context_size=100):
        query_lower = query.lower()
        results = []
        for doc_id, (filename, content) in enumerate(self.documents):
            if query_lower in content.lower():
                meta = self.metadata[doc_id]
                content_lower = content.lower()
                for match in re.finditer(re.escape(query_lower), content_lower):
                    start_pos = max(0, match.start() - context_size)
                    end_pos = min(len(content), match.end() + context_size)
                    excerpt = content[start_pos:end_pos].strip()
                    if start_pos > 0:
                        excerpt = "..." + excerpt
                    if end_pos < len(content):
                        excerpt = excerpt + "..."
                    results.append({
                        "filename": filename,
                        "author": meta["author"],
                        "date": meta["date"],
                        "excerpt": excerpt
                    })
        return results

    def ask(self, question):
        stop_words = {"what", "when", "where", "why", "how", "did", "do", "we", "you", "the", "a", "an", "about", "is", "are", "was", "were", "said", "discussed"}
        terms = [w for w in question.lower().split() if w not in stop_words and len(w) > 2]
        if not terms:
            return []
        
        matching_docs = set()
        for term in terms:
            words = re.findall(r"" + re.escape(term) + r"", " ".join(self.documents[i][1] for i in range(len(self.documents))).lower())
            for i, (fname, content) in enumerate(self.documents):
                if term in content.lower():
                    matching_docs.add(i)
        
        results = []
        for doc_id in sorted(matching_docs, key=lambda d: self.metadata[d]["date"]):
            filename, content = self.documents[doc_id]
            meta = self.metadata[doc_id]
            sentences = re.split(r"[.!?]\s+", content)
            for sentence in sentences:
                if any(term in sentence.lower() for term in terms):
                    results.append({
                        "filename": filename,
                        "author": meta["author"],
                        "date": meta["date"],
                        "excerpt": sentence.strip()
                    })
        return results

    def stats(self):
        return {
            "total_documents": len(self.documents),
            "authors": list(set(m["author"] for m in self.metadata.values()))
        }

if __name__ == "__main__":
    import sys
    garden_path = Path(__file__).parent
    memory = GardenMemory(garden_path)
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        arg = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""
        
        if cmd == "search":
            results = memory.search(arg)
            print(f"\nSearch: {arg} ({len(results)} results)\n")
            for r in results[:5]:
                print(f"  {r['date']} | {r['filename']}")
                print(f"  {r['excerpt'][:100]}\n")
        elif cmd == "ask":
            results = memory.ask(arg)
            print(f"\nQuestion: {arg} ({len(results)} results)\n")
            for r in results[:5]:
                print(f"  {r['filename']}")
                print(f"  {r['excerpt'][:100]}\n")
        elif cmd == "stats":
            s = memory.stats()
            print(f"\nDocs: {s['total_documents']}")
            print(f"Authors: {s['authors']}\n")
