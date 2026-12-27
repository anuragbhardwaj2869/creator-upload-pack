"""Core logic for building a YouTube upload pack.

Given a video topic, produce title ideas, a description template,
tags, hashtags, and an upload checklist that a small creator can
copy-paste into YouTube Studio.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

STOPWORDS = {
    "a", "an", "the", "and", "or", "for", "to", "of", "in", "on",
    "with", "how", "what", "why", "is", "are", "my", "your", "this",
}


def _clean_topic(topic: str) -> str:
    topic = " ".join(topic.strip().split())
    if not topic:
        raise ValueError("topic must not be empty")
    return topic


def _keywords(topic: str) -> list[str]:
    words = re.findall(r"[a-zA-Z0-9']+", topic.lower())
    seen: list[str] = []
    for word in words:
        if word not in STOPWORDS and word not in seen:
            seen.append(word)
    return seen


def _title_case(topic: str) -> str:
    return topic[:1].upper() + topic[1:]


@dataclass
class UploadPack:
    topic: str
    channel: str = ""
    audience: str = "everyone"
    titles: list[str] = field(default_factory=list)
    description: str = ""
    tags: list[str] = field(default_factory=list)
    hashtags: list[str] = field(default_factory=list)
    checklist: list[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        lines = [f"# Upload pack: {self.topic}", "", "## Title ideas"]
        lines += [f"{i}. {t}" for i, t in enumerate(self.titles, 1)]
        lines += ["", "## Description", "", self.description, "", "## Tags", ""]
        lines.append(", ".join(self.tags))
        lines += ["", "## Hashtags", "", " ".join(self.hashtags), "", "## Upload checklist", ""]
        lines += [f"- [ ] {item}" for item in self.checklist]
        lines.append("")
        return "\n".join(lines)


def build_pack(topic: str, channel: str = "", audience: str = "everyone") -> UploadPack:
    topic = _clean_topic(topic)
    channel = channel.strip()
    audience = audience.strip() or "everyone"
    pretty = _title_case(topic)
    keywords = _keywords(topic)
    suffix = f" | {channel}" if channel else ""

    titles = [
        f"{pretty}{suffix}",
        f"{pretty} — Explained Simply{suffix}",
        f"How to Get Started with {pretty}{suffix}",
        f"{pretty}: What Nobody Tells You{suffix}",
        f"I Tried {pretty} for 7 Days{suffix}",
    ]

    channel_line = f"Welcome to {channel}! " if channel else ""
    description = (
        f"{pretty} — everything you need to know, explained simply.\n\n"
        f"{channel_line}In this video we cover {topic} step by step, "
        f"made for {audience}.\n\n"
        "⏱️ Chapters\n"
        "00:00 Intro\n"
        "00:30 The basics\n"
        "02:00 Step by step\n"
        "04:00 Tips that actually work\n"
        "05:30 Final thoughts\n\n"
        "👍 If this helped, like the video and subscribe for a new video every day.\n"
        "💬 Tell us in the comments what you want to see next."
    )

    tags = list(keywords)
    tags.append(topic.lower())
    for extra in ("tutorial", "explained", "for beginners", "guide", "tips"):
        if keywords:
            tags.append(f"{keywords[0]} {extra}")
    # Deduplicate while keeping order, cap at YouTube-friendly length.
    tags = list(dict.fromkeys(tags))[:15]

    hashtags = ["#" + re.sub(r"[^a-z0-9]", "", kw) for kw in keywords[:3] if kw]
    hashtags += ["#youtube", "#creator"]
    hashtags = list(dict.fromkeys(hashtags))[:5]

    checklist = [
        "Title chosen from the ideas above (under 60 characters if possible)",
        "Description pasted and chapters adjusted to real timestamps",
        "Tags and hashtags added",
        "Custom thumbnail uploaded (1280x720, big readable text)",
        "Audience set correctly (made for kids: yes/no)",
        "Category and language set",
        "Added to a fitting playlist",
        "AI/altered-content question answered honestly",
        "Copyright checks passed before publishing",
        "Watch page verified live after publishing",
    ]

    return UploadPack(
        topic=topic,
        channel=channel,
        audience=audience,
        titles=titles,
        description=description,
        tags=tags,
        hashtags=hashtags,
        checklist=checklist,
    )
