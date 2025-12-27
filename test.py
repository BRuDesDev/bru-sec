import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter.scrolledtext import ScrolledText

def main():
    # 1. Create the main ttkbootstrap window
    root = ttk.Window(
        title="BRuSEC Shell",
        themename="superhero",  # or 'darkly', 'cyborg', etc.
        size=(1200, 600)
    )

    # 2. Create a menu bar
    menubar = tk.Menu(root)

    file_menu = tk.Menu(menubar, tearoff=0)
    file_menu.add_command(label="New", command=lambda: print("New clicked"))
    file_menu.add_command(label="Exit", command=root.destroy)
    menubar.add_cascade(label="File", menu=file_menu)

    edit_menu = tk.Menu(menubar, tearoff=0)
    edit_menu.add_command(label="Preferences")
    menubar.add_cascade(label="Edit", menu=edit_menu)

    help_menu = tk.Menu(menubar, tearoff=0)
    help_menu.add_command(label="Documentation")
    menubar.add_cascade(label="Help", menu=help_menu)

    root.config(menu=menubar)

    # 3. Create a main frame to hold the grid
    main_frame = ttk.Frame(root)
    main_frame.pack(fill=BOTH, expand=YES)

    # Configure 2 rows, 2 columns (for that 2x2 layout)
    main_frame.rowconfigure(0, weight=1)  # top row
    main_frame.rowconfigure(1, weight=1)  # bottom row
    main_frame.columnconfigure(0, weight=7)  # left column (70%)
    main_frame.columnconfigure(1, weight=3)  # right column (30%)

    # 4. Top-left: Console (ScrolledText)
    console_frame = ttk.Frame(main_frame, padding=5)
    console_frame.grid(row=0, column=0, sticky="nsew")

    console_text = ScrolledText(console_frame, wrap="word", font=("Courier", 10))
    console_text.pack(fill=BOTH, expand=YES)

    # 5. Top-right: Side Panel 1
    panel1 = ttk.LabelFrame(main_frame, text="Panel 1", padding=5)
    panel1.grid(row=0, column=1, sticky="nsew")

    # Example content in side panel 1
    ttk.Label(panel1, text="This is side panel 1").pack(pady=10)

    # 6. Bottom-left: Prompt area
    prompt_frame = ttk.Frame(main_frame, padding=5)
    prompt_frame.grid(row=1, column=0, sticky="nsew")

    prompt_entry = ttk.Entry(prompt_frame, bootstyle="info")
    prompt_entry.pack(fill=X, expand=YES)

    # 7. Bottom-right: Side Panel 2
    panel2 = ttk.LabelFrame(main_frame, text="Panel 2", padding=5)
    panel2.grid(row=1, column=1, sticky="nsew")

    ttk.Label(panel2, text="This is side panel 2").pack(pady=10)

    # 8. Add command handling for the prompt
    def on_enter(event):
        user_command = prompt_entry.get()
        # Show it in the console
        console_text.insert("end", f"</brusec> $ {user_command}\n")
        console_text.see("end")  # auto-scroll to end
        prompt_entry.delete(0, "end")
        # TODO: parse 'user_command' and run your sessions or other logic here

    prompt_entry.bind("<Return>", on_enter)

    root.mainloop()


if __name__ == "__main__":
    main()
