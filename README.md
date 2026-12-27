# TypeMaster – Typing Speed Tester

TypeMaster is a lightweight, offline typing-speed desktop application built with **Python 3**, **Tkinter**, and object-oriented programming. It uses only Python's built-in libraries—no packages, APIs, accounts, databases, or file storage are required.

## Features

- Modern dark interface with a responsive layout.
- **Easy**, **Medium**, and **Hard** random paragraphs.
- **30**, **60**, or **120** second sessions.
- Live character feedback:
  - **Green** — correct character.
  - **Red** — incorrect or extra character.
  - **Grey** — character not typed yet.
- Live timer, WPM, accuracy, correct-character, and incorrect-character statistics.
- Final results when time expires.
- Typing is disabled at zero seconds.
- **Restart** loads a fresh paragraph and resets the selected session.
- Non-blocking countdown implemented with Tkinter's `after()` method.

## Project Structure

```text
TypeMaster/
├── main.py           # Application entry point
├── gui.py            # Tkinter window, widgets, styling, and countdown
├── typing_engine.py  # Timer, character comparison, WPM, and accuracy logic
├── paragraphs.py     # Difficulty levels and random paragraph generator
├── .gitignore        # Excludes generated Python cache files
└── README.md         # Instructions and documentation
```

## Run on Windows with VS Code

### 1. Install Python 3

Download Python from [python.org](https://www.python.org/downloads/). During installation, select **Add python.exe to PATH**. Tkinter is included with the standard Windows Python installer.

To check the installation, open Command Prompt and run:

```bat
py -3 --version
```

### 2. Open the project in VS Code

1. Open VS Code.
2. Select **File → Open Folder**.
3. Choose the `TypeMaster` folder containing `main.py`.
4. Open the integrated terminal with **Terminal → New Terminal** or ``Ctrl+` ``.

The Microsoft Python extension is optional and convenient for interpreter selection, but it is **not required** to run this project.

### 3. Start the application

In the VS Code terminal, run:

```bat
py -3 main.py
```

If that command is unavailable, try:

```bat
python main.py
```

You do not need to run `pip install` or download anything else.

## How to Use

1. Choose a difficulty and timer duration.
2. Click **Restart** to load a new paragraph (changing either option also refreshes a ready or finished session).
3. Click the typing area and enter the first character. The countdown starts automatically.
4. Type the displayed paragraph. Backspace, cut, paste, and undo are supported.
5. Watch the character colors and live statistics.
6. When the timer reaches zero, typing is disabled and final results are shown.
7. Select **Restart** to try again.

## How Scores Are Calculated

For the current typed text:

```text
WPM = (total characters typed / 5) / elapsed time in minutes
Accuracy = (correct characters / total characters typed) * 100
```

- Characters are compared by position with the target paragraph.
- Mistyped characters and characters typed beyond the paragraph are incorrect.
- Untyped characters do not count toward accuracy.
- Backspacing updates the current text and statistics.
- Final WPM uses the selected duration when the timer expires.
- Empty input produces 0 WPM and 0% accuracy rather than a division error.

## Code Notes

- `ParagraphGenerator` validates difficulty levels and avoids immediately repeating a paragraph.
- `TypingEngine` is independent of Tkinter, making its logic straightforward to test.
- `TypingApp` owns the widgets and schedules countdown updates with `root.after()`; it never sleeps or blocks the interface.
- `time.monotonic()` provides reliable elapsed-time measurements.
- Invalid settings and Tkinter startup errors are handled with clear messages.

## Troubleshooting

- **`py` is not recognized:** use `python main.py`, or reinstall Python with **Add python.exe to PATH** selected.
- **`No module named tkinter`:** install the standard Python build from python.org with Tcl/Tk support. On Windows, Tkinter is normally included.
- **The window does not open:** confirm that you are running `main.py` from the `TypeMaster` folder and that your Windows desktop session is available.
