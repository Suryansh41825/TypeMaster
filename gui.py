"""Dark-themed Tkinter interface for TypeMaster."""

import tkinter as tk
from tkinter import messagebox, ttk

from paragraphs import ParagraphGenerator
from typing_engine import TypingEngine


class TypingApp:
    """Build the window and coordinate the GUI with the typing engine."""

    BACKGROUND = "#0B1120"
    CARD = "#111C2E"
    INPUT = "#0F172A"
    BORDER = "#29364D"
    TEXT = "#E5EAF2"
    MUTED = "#94A3B8"
    ACCENT = "#8B5CF6"
    CORRECT = "#34D399"
    INCORRECT = "#FB7185"
    PENDING = "#718096"

    def __init__(self, root):
        self.root = root
        self.paragraph_generator = ParagraphGenerator()
        self.engine = None
        self.timer_job = None
        self.session_finished = False
        self._resetting_input = False

        self.difficulty_var = tk.StringVar(value="Easy")
        self.timer_var = tk.StringVar(value="30")
        self.time_var = tk.StringVar(value="30 s")
        self.wpm_var = tk.StringVar(value="0")
        self.accuracy_var = tk.StringVar(value="0.0%")
        self.correct_var = tk.StringVar(value="0")
        self.incorrect_var = tk.StringVar(value="0")
        self.paragraph_info_var = tk.StringVar()
        self.status_var = tk.StringVar()

        self._configure_window()
        self._configure_styles()
        self._build_widgets()

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.restart()

    def _configure_window(self):
        """Set window defaults and allow the main content to resize."""
        self.root.title("TypeMaster – Typing Speed Tester")
        self.root.geometry("1000x760")
        self.root.minsize(800, 660)
        self.root.configure(background=self.BACKGROUND)
        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)

    def _configure_styles(self):
        """Create reusable dark-theme styles for ttk widgets."""
        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except tk.TclError:
            # The current theme is a safe fallback on uncommon Tk builds.
            pass

        style.configure("App.TFrame", background=self.BACKGROUND)
        style.configure("Card.TFrame", background=self.CARD)
        style.configure("Text.TFrame", background=self.INPUT)
        style.configure(
            "App.TLabel",
            background=self.BACKGROUND,
            foreground=self.TEXT,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Card.TLabel",
            background=self.CARD,
            foreground=self.TEXT,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Title.TLabel",
            background=self.BACKGROUND,
            foreground=self.TEXT,
            font=("Segoe UI", 25, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background=self.BACKGROUND,
            foreground=self.MUTED,
            font=("Segoe UI", 11),
        )
        style.configure(
            "Section.TLabel",
            background=self.CARD,
            foreground=self.TEXT,
            font=("Segoe UI", 11, "bold"),
        )
        style.configure(
            "MutedCard.TLabel",
            background=self.CARD,
            foreground=self.MUTED,
            font=("Segoe UI", 9),
        )
        style.configure(
            "StatTitle.TLabel",
            background=self.CARD,
            foreground=self.MUTED,
            font=("Segoe UI", 9, "bold"),
        )
        style.configure(
            "StatValue.TLabel",
            background=self.CARD,
            foreground=self.TEXT,
            font=("Segoe UI", 20, "bold"),
        )
        style.configure(
            "CorrectValue.TLabel",
            background=self.CARD,
            foreground=self.CORRECT,
            font=("Segoe UI", 20, "bold"),
        )
        style.configure(
            "IncorrectValue.TLabel",
            background=self.CARD,
            foreground=self.INCORRECT,
            font=("Segoe UI", 20, "bold"),
        )
        style.configure(
            "Status.TLabel",
            background=self.BACKGROUND,
            foreground=self.MUTED,
            font=("Segoe UI", 10, "italic"),
        )
        style.configure(
            "Accent.TButton",
            background=self.ACCENT,
            foreground="#FFFFFF",
            borderwidth=0,
            padding=(18, 9),
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "Accent.TButton",
            background=[("pressed", "#6D28D9"), ("active", "#7C3AED")],
            foreground=[("disabled", self.MUTED)],
        )
        style.configure(
            "App.TCombobox",
            fieldbackground=self.INPUT,
            background=self.CARD,
            foreground=self.TEXT,
            bordercolor=self.BORDER,
            arrowcolor=self.TEXT,
            padding=5,
            font=("Segoe UI", 10),
        )
        style.map(
            "App.TCombobox",
            fieldbackground=[("readonly", self.INPUT), ("disabled", self.CARD)],
            foreground=[("readonly", self.TEXT), ("disabled", self.MUTED)],
            selectbackground=[("readonly", self.INPUT)],
            selectforeground=[("readonly", self.TEXT)],
        )

    def _build_widgets(self):
        """Create and lay out all application widgets."""
        main = ttk.Frame(self.root, style="App.TFrame", padding=20)
        main.grid(row=0, column=0, sticky="nsew")
        main.columnconfigure(0, weight=1)
        main.rowconfigure(3, weight=3)
        main.rowconfigure(4, weight=2)

        self._build_header(main)
        self._build_settings(main)
        self._build_statistics(main)
        self._build_passage(main)
        self._build_input(main)

        ttk.Label(
            main,
            textvariable=self.status_var,
            style="Status.TLabel",
            anchor="center",
        ).grid(row=5, column=0, sticky="ew", pady=(12, 2))
        ttk.Label(
            main,
            text="WPM = (characters / 5) / minutes     •     Accuracy = correct / typed × 100",
            style="Status.TLabel",
            anchor="center",
        ).grid(row=6, column=0, sticky="ew", pady=(2, 0))

    def _build_header(self, parent):
        header = ttk.Frame(parent, style="App.TFrame")
        header.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        header.columnconfigure(0, weight=1)

        ttk.Label(header, text="TypeMaster", style="Title.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        ttk.Label(
            header,
            text="Typing Speed Tester  /  Fast. Accurate. Offline.",
            style="Subtitle.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(2, 0))

    def _build_settings(self, parent):
        settings = ttk.Frame(parent, style="Card.TFrame", padding=14)
        settings.grid(row=1, column=0, sticky="ew", pady=(0, 12))
        settings.columnconfigure(6, weight=1)

        ttk.Label(settings, text="Difficulty", style="Card.TLabel").grid(
            row=0, column=0, padx=(0, 8), sticky="w"
        )
        self.difficulty_box = ttk.Combobox(
            settings,
            textvariable=self.difficulty_var,
            values=ParagraphGenerator.DIFFICULTIES,
            state="readonly",
            width=12,
            style="App.TCombobox",
        )
        self.difficulty_box.grid(row=0, column=1, padx=(0, 20))
        self.difficulty_box.bind("<<ComboboxSelected>>", self._on_setting_changed)

        ttk.Label(settings, text="Timer", style="Card.TLabel").grid(
            row=0, column=2, padx=(0, 8), sticky="w"
        )
        self.timer_box = ttk.Combobox(
            settings,
            textvariable=self.timer_var,
            values=("30", "60", "120"),
            state="readonly",
            width=8,
            style="App.TCombobox",
        )
        self.timer_box.grid(row=0, column=3, padx=(0, 20))
        self.timer_box.bind("<<ComboboxSelected>>", self._on_setting_changed)

        ttk.Label(
            settings,
            text="Seconds",
            style="MutedCard.TLabel",
        ).grid(row=0, column=4, padx=(0, 20), sticky="w")
        ttk.Button(
            settings,
            text="Restart",
            command=self.restart,
            style="Accent.TButton",
            cursor="hand2",
        ).grid(row=0, column=5, padx=(0, 16))
        ttk.Label(
            settings,
            text="Timer starts with your first character",
            style="MutedCard.TLabel",
            anchor="e",
        ).grid(row=0, column=6, sticky="e")

    def _build_statistics(self, parent):
        stats = ttk.Frame(parent, style="App.TFrame")
        stats.grid(row=2, column=0, sticky="ew", pady=(0, 12))
        for column in range(5):
            stats.columnconfigure(column, weight=1, uniform="stats")

        self._create_stat_card(stats, 0, "TIME LEFT", self.time_var)
        self._create_stat_card(stats, 1, "WPM", self.wpm_var)
        self._create_stat_card(stats, 2, "ACCURACY", self.accuracy_var)
        self._create_stat_card(
            stats, 3, "CORRECT", self.correct_var, "CorrectValue.TLabel"
        )
        self._create_stat_card(
            stats, 4, "INCORRECT", self.incorrect_var, "IncorrectValue.TLabel"
        )

    def _create_stat_card(self, parent, column, title, variable, value_style="StatValue.TLabel"):
        card = ttk.Frame(parent, style="Card.TFrame", padding=(12, 10))
        card.grid(row=0, column=column, sticky="nsew", padx=(0 if column == 0 else 5, 0))
        ttk.Label(card, text=title, style="StatTitle.TLabel").pack(anchor="w")
        ttk.Label(card, textvariable=variable, style=value_style).pack(
            anchor="w", pady=(2, 0)
        )

    def _build_passage(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=14)
        card.grid(row=3, column=0, sticky="nsew", pady=(0, 12))
        card.columnconfigure(0, weight=1)
        card.rowconfigure(1, weight=1)

        header = ttk.Frame(card, style="Card.TFrame")
        header.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        header.columnconfigure(0, weight=1)
        ttk.Label(header, text="TARGET PARAGRAPH", style="Section.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        ttk.Label(
            header,
            textvariable=self.paragraph_info_var,
            style="MutedCard.TLabel",
        ).grid(row=0, column=1, sticky="e")

        self.passage_text = tk.Text(
            card,
            height=7,
            wrap="word",
            background=self.INPUT,
            foreground=self.PENDING,
            insertbackground=self.TEXT,
            selectbackground="#334155",
            selectforeground=self.TEXT,
            highlightbackground=self.BORDER,
            highlightcolor=self.ACCENT,
            highlightthickness=1,
            borderwidth=0,
            padx=14,
            pady=12,
            font=("Consolas", 13),
            cursor="arrow",
            takefocus=0,
            state="disabled",
        )
        self.passage_text.grid(row=1, column=0, sticky="nsew")
        self.passage_text.tag_configure("pending", foreground=self.PENDING)
        self.passage_text.tag_configure("correct", foreground=self.CORRECT)
        self.passage_text.tag_configure(
            "incorrect", foreground=self.INCORRECT, underline=True
        )
        self.passage_text.tag_configure("current", background="#334155")

    def _build_input(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=14)
        card.grid(row=4, column=0, sticky="nsew")
        card.columnconfigure(0, weight=1)
        card.rowconfigure(1, weight=1)

        header = ttk.Frame(card, style="Card.TFrame")
        header.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        header.columnconfigure(0, weight=1)
        ttk.Label(header, text="TYPE HERE", style="Section.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        ttk.Label(
            header,
            text="Green = correct   •   Red = fix it   •   Grey = waiting",
            style="MutedCard.TLabel",
        ).grid(row=0, column=1, sticky="e")

        self.input_text = tk.Text(
            card,
            height=4,
            wrap="word",
            undo=True,
            background=self.INPUT,
            foreground=self.TEXT,
            insertbackground=self.TEXT,
            selectbackground="#4C1D95",
            selectforeground=self.TEXT,
            highlightbackground=self.BORDER,
            highlightcolor=self.ACCENT,
            highlightthickness=1,
            borderwidth=0,
            padx=14,
            pady=12,
            font=("Segoe UI", 13),
        )
        self.input_text.grid(row=1, column=0, sticky="nsew")
        self.input_text.bind("<<Modified>>", self._on_input_modified)

    def restart(self):
        """Create a fresh engine, clear input, and load a random paragraph."""
        try:
            difficulty = self.difficulty_var.get()
            duration = int(self.timer_var.get())
            paragraph = self.paragraph_generator.generate_paragraph(difficulty)
            new_engine = TypingEngine(paragraph, duration)
        except (TypeError, ValueError) as error:
            messagebox.showerror(
                "TypeMaster – Invalid Settings",
                "Could not start the session.\n\n{}".format(error),
                parent=self.root,
            )
            return

        self._cancel_timer()
        self.engine = new_engine
        self.session_finished = False
        self._replace_input_text("")
        self._set_settings_disabled(False)
        self._render_passage()
        self._update_stats()

        self.paragraph_info_var.set("{}  •  {} seconds".format(difficulty, duration))
        self.status_var.set("Ready! Start typing and the countdown will begin.")
        self.input_text.focus_set()

    def _replace_input_text(self, text):
        """Change input programmatically without treating it as user typing."""
        self._resetting_input = True
        try:
            self.input_text.configure(state="normal")
            self.input_text.delete("1.0", tk.END)
            if text:
                self.input_text.insert("1.0", text)
            self.input_text.edit_modified(False)
        finally:
            self._resetting_input = False

    def _on_setting_changed(self, _event=None):
        """Refresh ready/finished sessions when a new option is selected."""
        if (
            self.engine is None
            or not self.engine.is_started
            or self.engine.is_finished
        ):
            self.restart()

    def _set_settings_disabled(self, disabled):
        state = "disabled" if disabled else "readonly"
        self.difficulty_box.configure(state=state)
        self.timer_box.configure(state=state)

    def _on_input_modified(self, _event=None):
        """Process typing, paste, cut, undo, and backspace through one event."""
        if self._resetting_input or self.engine is None or self.session_finished:
            return
        if not self.input_text.edit_modified():
            return

        # Resetting this flag prevents duplicate modified events.
        self.input_text.edit_modified(False)
        text = self.input_text.get("1.0", "end-1c")

        if self.engine.is_finished:
            self._replace_input_text(self.engine.typed_text)
            self._finish_session()
            return

        if not self.engine.set_typed_text(text):
            # Reject a keystroke that arrived after the deadline.
            self._replace_input_text(self.engine.typed_text)
            self._finish_session()
            return

        self._render_passage()
        self._update_stats()

        if self.engine.is_started:
            self._set_settings_disabled(True)
            self.status_var.set("Session in progress — stay relaxed and accurate!")
            if self.timer_job is None:
                self.timer_job = self.root.after(200, self._countdown)
        else:
            self.status_var.set("Ready! Start typing and the countdown will begin.")

    def _countdown(self):
        """Refresh the timer with after(); never block the Tk event loop."""
        self.timer_job = None
        if self.engine is None or self.session_finished:
            return

        self._update_stats()
        if self.engine.is_finished:
            self._finish_session()
            return

        self.timer_job = self.root.after(200, self._countdown)

    def _render_passage(self):
        """Color each target character and show extra input in red."""
        if self.engine is None:
            return

        paragraph = self.engine.paragraph
        typed = self.engine.typed_text
        extra = typed[len(paragraph):]
        display_text = paragraph + extra

        self.passage_text.configure(state="normal")
        self.passage_text.delete("1.0", tk.END)
        self.passage_text.insert("1.0", display_text)
        self.passage_text.tag_add("pending", "1.0", "1.0+{}c".format(len(paragraph)))

        for index, character in enumerate(typed):
            is_correct = index < len(paragraph) and character == paragraph[index]
            tag = "correct" if is_correct else "incorrect"
            self.passage_text.tag_add(
                tag, "1.0+{}c".format(index), "1.0+{}c".format(index + 1)
            )

        # Highlight the next expected character without changing its color.
        if len(typed) < len(display_text):
            self.passage_text.tag_add(
                "current",
                "1.0+{}c".format(len(typed)),
                "1.0+{}c".format(len(typed) + 1),
            )

        self.passage_text.configure(state="disabled")

    def _update_stats(self):
        """Update all statistic labels and return the latest results."""
        if self.engine is None:
            return None

        results = self.engine.get_results()
        seconds_left = int(results["remaining"] + 0.999)
        self.time_var.set("{} s".format(seconds_left))
        self.wpm_var.set("{:.0f}".format(results["wpm"]))
        self.accuracy_var.set("{:.1f}%".format(results["accuracy"]))
        self.correct_var.set(str(results["correct"]))
        self.incorrect_var.set(str(results["incorrect"]))
        return results

    def _finish_session(self):
        """Lock input and present final results exactly once."""
        if self.engine is None or self.session_finished:
            return

        self.session_finished = True
        self._cancel_timer()
        self.input_text.configure(state="disabled")
        self._set_settings_disabled(False)
        self._render_passage()
        results = self._update_stats()
        self.status_var.set(
            "Time's up! Final: {:.0f} WPM  •  {:.1f}% accuracy. Restart to try again.".format(
                results["wpm"], results["accuracy"]
            )
        )

    def _cancel_timer(self):
        """Cancel a pending after() callback if one exists."""
        if self.timer_job is not None:
            try:
                self.root.after_cancel(self.timer_job)
            except tk.TclError:
                # The callback may already have run during window shutdown.
                pass
            self.timer_job = None

    def on_close(self):
        """Cancel callbacks before destroying the window."""
        self._cancel_timer()
        self.root.destroy()
