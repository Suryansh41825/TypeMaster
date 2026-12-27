"""Entry point for the TypeMaster desktop application."""

import tkinter as tk

from gui import TypingApp


def main():
    """Create the window and run the application event loop."""
    try:
        root = tk.Tk()
        app = TypingApp(root)
        root.mainloop()
    except tk.TclError as error:
        # This also gives a useful message if Tkinter cannot open a display.
        print("TypeMaster could not open its window.")
        print("Make sure Python was installed with Tcl/Tk support.")
        print("Technical details: {}".format(error))
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
