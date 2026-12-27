"""Random practice paragraphs for the TypeMaster application."""

import random


class ParagraphGenerator:
    """Select random paragraphs for each supported difficulty level."""

    DIFFICULTIES = ("Easy", "Medium", "Hard")

    PARAGRAPHS = {
        "Easy": (
            "The quick brown fox jumps over the lazy dog. A bright sun warms the quiet street.",
            "Practice every day and your typing will improve. Slow and steady wins the race.",
            "I like to read a good book and drink warm tea when the rain starts to fall.",
            "The small cat sat on the mat and watched the birds outside the open window.",
            "A kind friend can make a hard day feel light. Smile and share your happy thoughts.",
            "We walk to the park in the morning. The green trees and blue sky look so calm.",
        ),
        "Medium": (
            "Technology connects people across the world, but clear communication still depends on patience, practice, and thoughtful choices.",
            "The library was quiet except for the turning pages and the occasional whisper between two students.",
            "Learning to type quickly takes time; focus on accuracy first, and let your speed grow naturally.",
            "After the long journey, we finally reached the village, where friendly faces and warm meals awaited us.",
            "A balanced routine includes focused work, regular breaks, healthy meals, and enough sleep each night.",
            "The athlete trained before sunrise, carefully improving every movement while chasing a personal best.",
        ),
        "Hard": (
            "In 2026, the project's budget increased by 15%; however, the team refused to compromise on quality or security.",
            "Dr. Patel said, \"Precision matters!\" Then she checked the data—again—before submitting the final report.",
            "The password combined uppercase letters, lowercase letters, numbers, and symbols: T7!mQ2@xL9#pR4$.",
            "Although the road was steep and winding (especially near the old bridge), we arrived before sunset.",
            "Email: typemaster@example.com; Phone: +1-555-0142. Please review sections 3.2, 4.1, and 7 before Friday!",
            "Why did the developer smile? Because the bug was fixed, the tests passed, and the code finally worked—as expected!",
        ),
    }

    def __init__(self):
        """Remember the previous paragraph so the same one is not repeated."""
        self._last_paragraphs = {level: None for level in self.DIFFICULTIES}

    def generate_paragraph(self, difficulty):
        """Return a random paragraph or raise ValueError for an unknown level."""
        if not isinstance(difficulty, str):
            raise ValueError("Difficulty must be Easy, Medium, or Hard.")

        level = difficulty.strip().capitalize()
        if level not in self.PARAGRAPHS:
            raise ValueError("Difficulty must be Easy, Medium, or Hard.")

        choices = self.PARAGRAPHS[level]
        previous = self._last_paragraphs[level]
        candidates = [text for text in choices if text != previous]

        # The fallback also makes this method safe if a level has one paragraph.
        paragraph = random.choice(candidates or list(choices))
        self._last_paragraphs[level] = paragraph
        return paragraph
