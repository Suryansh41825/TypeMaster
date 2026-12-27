"""Typing logic, timing, and score calculations for TypeMaster."""

import time


class TypingEngine:
    """Keep track of one typing session without depending on the GUI."""

    def __init__(self, paragraph, duration, clock=None):
        """Create a session with a non-empty paragraph and positive duration.

        ``clock`` is optional and mainly useful for testing. The application
        uses time.monotonic(), which is not affected by system clock changes.
        """
        if not isinstance(paragraph, str) or not paragraph.strip():
            raise ValueError("A non-empty paragraph is required.")
        if (
            isinstance(duration, bool)
            or not isinstance(duration, (int, float))
            or duration <= 0
        ):
            raise ValueError("Duration must be a positive number of seconds.")

        self.paragraph = paragraph
        self.duration = float(duration)
        self.typed_text = ""
        self.started_at = None
        self._clock = clock or time.monotonic

        if not callable(self._clock):
            raise TypeError("clock must be callable.")

    @property
    def is_started(self):
        """Return True after the first character has been entered."""
        return self.started_at is not None

    @property
    def elapsed_time(self):
        """Return elapsed seconds, capped at the selected duration."""
        if self.started_at is None:
            return 0.0

        elapsed = max(0.0, self._clock() - self.started_at)
        return min(self.duration, elapsed)

    @property
    def remaining_time(self):
        """Return the number of seconds left in the session."""
        return max(0.0, self.duration - self.elapsed_time)

    @property
    def is_finished(self):
        """Return True when the countdown has expired."""
        return self.is_started and self.remaining_time <= 0.0

    def start(self):
        """Start the timer once; return False if the session already expired."""
        if self.is_finished:
            return False
        if self.started_at is None:
            self.started_at = self._clock()
        return True

    def set_typed_text(self, text):
        """Update the current input and start the timer on the first character.

        Input is rejected after expiry. The return value tells the GUI whether
        the supplied text was accepted.
        """
        if not isinstance(text, str):
            raise TypeError("Typed text must be a string.")
        if self.is_finished:
            return False

        if text and not self.is_started:
            self.start()

        self.typed_text = text
        return True

    def get_results(self):
        """Calculate live or final statistics using the current typed text."""
        total = len(self.typed_text)
        correct = 0

        for index, character in enumerate(self.typed_text):
            if index < len(self.paragraph) and character == self.paragraph[index]:
                correct += 1

        # Mistyped and extra characters both count as incorrect.
        incorrect = total - correct
        accuracy = (correct / total) * 100 if total else 0.0
        elapsed = self.elapsed_time
        wpm = ((total / 5) / (elapsed / 60)) if elapsed > 0 else 0.0

        return {
            "wpm": wpm,
            "accuracy": accuracy,
            "correct": correct,
            "incorrect": incorrect,
            "total": total,
            "elapsed": elapsed,
            "remaining": max(0.0, self.duration - elapsed),
        }
