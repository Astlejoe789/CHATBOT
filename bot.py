from __future__ import annotations
import json
import re
from dataclasses import dataclass
from typing import List, Dict
import random

@dataclass
class Intent:
    tag: str
    patterns: List[str]
    responses: List[str]

class SimpleIntentMatcher:
    """
    A tiny, zero-dependency intent matcher.
    - Lowercases input
    - Checks keyword overlaps with example patterns
    - Falls back if no intent crosses a match score threshold
    """
    def __init__(self, intents: List[Intent], threshold: float = 0.25):
        self.intents = intents
        self.threshold = threshold

        # Precompute keyword sets for patterns
        self.intent_keywords = []
        for intent in intents:
            kw_sets = []
            for p in intent.patterns:
                tokens = self._tokenize(p)
                kw_sets.append(tokens)
            self.intent_keywords.append((intent, kw_sets))

    def _tokenize(self, text: str) -> set:
        text = text.lower()
        # Keep letters and numbers, split on non-alphanumerics
        tokens = re.findall(r"[a-z0-9']+", text)
        # remove very short tokens to reduce noise
        return {t for t in tokens if len(t) > 2}

    def score(self, user_text: str, pattern_tokens: set) -> float:
        if not pattern_tokens:
            return 0.0
        utoks = self._tokenize(user_text)
        if not utoks:
            return 0.0
        overlap = utoks.intersection(pattern_tokens)
        return len(overlap) / len(pattern_tokens)

    def predict_tag(self, user_text: str) -> str | None:
        best_tag = None
        best_score = 0.0
        for intent, kw_sets in self.intent_keywords:
            # take best pattern score for this intent
            intent_score = 0.0
            for kws in kw_sets:
                intent_score = max(intent_score, self.score(user_text, kws))
            if intent_score > best_score:
                best_score = intent_score
                best_tag = intent.tag
        if best_score >= self.threshold:
            return best_tag
        return None

class ChatBot:
    def __init__(self, intents_path: str = "intents.json", threshold: float = 0.25):
        with open(intents_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.intents: List[Intent] = [Intent(**i) for i in data["intents"]]
        self.matcher = SimpleIntentMatcher(self.intents, threshold=threshold)

        # Build direct lookup
        self.responses_by_tag: Dict[str, List[str]] = {i.tag: i.responses for i in self.intents}

    def reply(self, user_text: str) -> str:
        tag = self.matcher.predict_tag(user_text)
        if tag is None:
            tag = "fallback"
        choices = self.responses_by_tag.get(tag, self.responses_by_tag.get("fallback", ["I'm not sure."]))
        return random.choice(choices)
