import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
import ttkbootstrap as ttkb
from datetime import datetime
from ascii_art import brusec_3d, help_ascii, sessions_ascii
from tabulate import tabulate

OUTPUT_FONT_SIZE = 12

#######################################################
#              DATA / DATABASE STUBS                  #
#######################################################
# TODO: Setup a real database for sessions and loot | Use Supabase?

SESSIONS_DB = {
    "default": {
        "id": 0,
        "name": "default",
        "creation_date": datetime.now().strftime("%m-%d-%Y %H:%M:%S"),
        "has_loot": False
    },
    "admin": {
        "id": 1,
        "name": "admin",
        "creation_date": datetime.now().strftime("%m-%d-%Y %H:%M:%S"),
        "has_loot": False
    }
}

ACTIVE_SESSION = "default"   # This is the automatic sessions we start up with
ADMIN_SESSION = "admin"   # This is an already created session that can be used by admin for debugging, etc.



###############################################################################
# SESSION COMMANDS
###############################################################################
def sessions_help():
    help_text = (
        "---------------------------------------------------------------\n"
        "\n"
        f"{sessions_ascii}"
        "\n"
        f"{help_ascii}"
        "• \n"
        "• Sessions are similar to a virtual environment [in a Python project]\n"
        "•                             OR like 'Workplaces' within metasploit.\n"
        "• \n"
        "• All loot & data discovered during scans/sniffing/capturing\n"
        "•                                packets saved to database\n"
        "• \n"
        "• help               - Show the below commands for session management\n"
        "• list               - List all existing sessions\n"
        "• new <name>         - Create a new session called <name>\n"
        "• start, run <name>  - Start an existing session by name\n"
        "• remove, rm         - Remove currently existing session\n"
        "• suspend            - Save all data, and close an active session\n"
        "• exit               - Exit active session without saving\n"
        "• save <name>        - Save all current data under its name\n"
        "• \n"
        "• Basic Usage, e.g.: sessions new <session_name> \n"
        "• Result: create a new session and name it <session_name>\n"
        "• \n"
        "• Combine Commands: sessions new <session_name> run\n"
        "• Results: create a new session named <session_name>, and run it. In one line\n"
        "\n"
        "---------------------------------------------------------------\n"
    )
    return help_text


def list_sessions():
    """
    Returns a string containing a nicely formatted ASCII ulle of sessions.
    """
    global ACTIVE_SESSION

    table_data = []
    for session_key, session_info in SESSIONS_DB.items():
        up_marker = "*" if session_key == ACTIVE_SESSION else ""
        row = [
            up_marker,
            session_info["id"],  # numeric
            session_info["name"],  # text
            session_info["creation_date"],  # text
            "Yes" if session_info["has_loot"] else "No"
        ]
        table_data.append(row)

    headers = ["Up", "ID", "Name", "Creation Date", "Has Loot"]

    # tabulate call
    table_str = tabulate(
        table_data,
        headers=headers,
        tablefmt="psql",
        showindex=False,
        colalign=("center", "center", "left", "left", "center")
    )
    return table_str


def create_new_session(session_name):
    global SESSIONS_DB
    if session_name in SESSIONS_DB:
        return f"Session '{session_name}' already exists."

    new_id = max(s['id'] for s in SESSIONS_DB.values()) + 1
    SESSIONS_DB[session_name] = {
        "id": new_id,
        "name": session_name,
        "creation_date": datetime.now().strftime("%m-%d-%Y %H:%M:%S"),
        "has_loot": False
    }
    return f"Session '{session_name}' created (ID: {new_id})."


def remove_session(target):
    global SESSIONS_DB, ACTIVE_SESSION

    if target == "default" or target == "0":
        return "Cannot remove the default session."

    # Attempt to find by name or ID
    for key, data in list(SESSIONS_DB.items()):
        if key == target or str(data["id"]) == target:
            if ACTIVE_SESSION == key:
                ACTIVE_SESSION = "default"
            del SESSIONS_DB[key]
            return f"Session '{target}' removed successfully."
    return f"Session '{target}' not found."


def start_session(session_name):
    global ACTIVE_SESSION, SESSIONS_DB
    if session_name not in SESSIONS_DB:
        return f"Session '{session_name}' not found."
    ACTIVE_SESSION = session_name
    return f"Switched to session: {session_name}"


def suspend_session():
    global ACTIVE_SESSION
    if ACTIVE_SESSION == "default":
        return "You are in the default session. There's nothing to suspend."
    old_sess = ACTIVE_SESSION
    ACTIVE_SESSION = "default"
    return f"Session '{old_sess}' suspended. Now in 'default'."


def exit_session():
    global ACTIVE_SESSION
    if ACTIVE_SESSION == "default":
        return "You are in the default session. There's nothing to exit."
    old_sess = ACTIVE_SESSION
    ACTIVE_SESSION = "default"
    return f"Session '{old_sess}' exited. Now in 'default'."


def save_session(session_name):
    if session_name not in SESSIONS_DB:
        return f"Session '{session_name}' not found. Cannot save."
    return f"Session '{session_name}' saved successfully."


def shortcut_save():
    if ACTIVE_SESSION == "default":
        return "You're in 'default' session; nothing special to save."
    return save_session(ACTIVE_SESSION)


def handle_sessions_command(command_line):
    """
    Parse sub cmds & subsub cmds starting with 'sessions' and dispatch accordingly.
    """
    parts = command_line.split()
    if len(parts) < 2:
        return "Invalid sessions command. Try 'sessions help'."

    subcmd = parts[1].lower()
    if subcmd == "help":
        return sessions_help()
    elif subcmd == "list":
        return list_sessions()
    elif subcmd == "new":
        if len(parts) < 3:
            return "Usage: sessions new <session_name>."
        elif len(parts) == 4:
            subsubcmd = parts[3].lower()
            if subsubcmd in ["start", "run"]:
                creation_msg = create_new_session(parts[2])
                start_msg = start_session(parts[2])
                # Return both messages in a single string
                return f"{creation_msg}\n{start_msg}"
            else:
                return "Usage: sessions new <session_name> start"
        return create_new_session(parts[2])
    elif subcmd in ["remove", "rm"]:
        if len(parts) < 3:
            return "Usage: sessions remove <session_name>"
        return remove_session(parts[2])
    elif subcmd in ["start", "run"]:
        if len(parts) < 3:
            return "Usage: sessions start <session_name>"
        return start_session(parts[2])
    elif subcmd == "suspend":
        return suspend_session()
    elif subcmd == "exit":
        return exit_session()
    elif subcmd == "save":
        if len(parts) < 3:
            return "Usage: sessions save <session_name>"
        return save_session(parts[2])
    else:
        return f"Unknown sessions command: {subcmd}"


###############################################################################
# MAIN SHELL CLASS
###############################################################################
class BruSecShell(ttkb.Window):
    """
    A GUI shell using tkinter + ttk + ttkbootstrap.
    It has:
    - A top menu bar
    - A ScrolledText area for output
    - An Entry widget at the bottom for commands
    - A side panel with interactive controls (checkboxes, toggles, etc.)
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title("BRuSEC Shell")
        self.geometry("1000x650")

        # Switch to "darkly" theme for a vivid look; you can revert to "superhero" if you prefer
        self.style.theme_use("vapor")

        # Track some interactive widget states (checkbox, toggle, etc.)
        self.example_checkbox_var = tk.BooleanVar(value=False)
        self.example_toggle_var = tk.BooleanVar(value=True)

        # Build the GUI
        self._build_menu()
        self._build_main_layout()

        # Display initial ASCII art & welcome
        self._display_welcome()

    def _build_menu(self):
        """
        Create a top menu (File, Edit, View, Help) and attach it to our window.
        """
        menubar = tk.Menu(self)

        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Exit", command=self.destroy)
        menubar.add_cascade(label="File", menu=filemenu)

        editmenu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=editmenu)

        viewmenu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=viewmenu)

        helpmenu = tk.Menu(menubar, tearoff=0)
        helpmenu.add_command(label="Help", command=lambda: self._append_output(self.show_help()))
        menubar.add_cascade(label="Help", menu=helpmenu)

        self.config(menu=menubar)

    def _build_main_layout(self):
        """
        Build the main layout:
          +-----------------------------------+-------------------+
          |  ScrolledText (output)            |                   |
          |  (Shell messages)                 |   Side Panel      |
          |                                   |  (checkboxes,etc.)|
          +-----------------------------------+-------------------+
          |       Prompt & Entry             (across bottom)      |
          +-------------------------------------------------------+
        """
        # Outermost frame to hold everything
        main_frame = ttk.Frame(self)
        main_frame.pack(fill="both", expand=True)

        # Use grid geometry manager inside main_frame
        main_frame.columnconfigure(0, weight=4)  # For output area
        main_frame.columnconfigure(1, weight=1)  # For side panel
        main_frame.rowconfigure(0, weight=1)  # For scrolled text
        main_frame.rowconfigure(1, weight=0)  # For prompt

        # Create output (ScrolledText) in the left area
        self.output_box = ScrolledText(
            main_frame,
            wrap="word",
            font=("Courier New", OUTPUT_FONT_SIZE)
        )
        self.output_box.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        self.output_box.config(state="disabled")

        # Create side panel on the right
        self._build_side_panel(main_frame)

        # Prompt frame (bottom)
        prompt_frame = ttk.Frame(main_frame)
        prompt_frame.grid(row=1, column=0, columnspan=2, sticky="ew", padx=5, pady=5)

        # The prompt label
        self.prompt_label = ttk.Label(prompt_frame, text="</brusec/>$")
        self.prompt_label.pack(side="left", padx=(0, 5))

        # Command entry
        self.command_entry = ttk.Entry(prompt_frame, width=80)
        self.command_entry.pack(side="left", fill="x", expand=True)
        self.command_entry.bind("<Return>", self._on_enter_pressed)

        # Submit button
        submit_button = ttk.Button(prompt_frame, text="Send", command=self._process_command)
        submit_button.pack(side="left", padx=5)

    def _build_side_panel(self, parent):
        """
        Side panel for interactive widgets, toggles, etc.
        """
        side_panel = ttk.Frame(parent)
        side_panel.grid(row=0, column=1, sticky="ns", padx=5, pady=5)

        # Example label
        side_label = ttk.Label(side_panel, text="Interactive Controls", style="primary.TLabel")
        side_label.pack(pady=10)

        # Example checkbox
        self.checkbox = ttk.Checkbutton(
            side_panel,
            text="Example Checkbox",
            variable=self.example_checkbox_var,
            style="info.TCheckbutton"
        )
        self.checkbox.pack(pady=5, anchor="w")

        # Example toggle switch
        # Ttkbootstrap includes a "Switch" widget you can try:
        # Instead of ttkb.Switch(...) do:
        self.toggle = ttkb.Checkbutton(
            master=side_panel,
            text="Example Toggle Switch",
            variable=self.example_toggle_var,
            bootstyle="success-switch"
        )
        self.toggle.pack(pady=5, anchor="w")

        # You can add more widgets here: radio buttons, dropdowns, etc.
        # This is just to demonstrate the concept of a more "interactive" shell panel.

    def _display_welcome(self):
        """
        Print initial ASCII art and welcome message in the output box.
        """
        ascii_art = f"{brusec_3d}"
        welcome_text = (
            f"{ascii_art}\n"
            "Welcome to the BRuSEC Shell! Let's do something fun!\n"
            "Type 'help' to see available commands.\n\n"
        )
        self._append_output(welcome_text, tag="info")

    def _append_output(self, text: str, tag=None):
        """
        Append text to the ScrolledText output box (making it temporarily writable).
        Also optionally apply a text tag for colored or styled output.
        """
        self.output_box.config(state="normal")
        start_index = self.output_box.index("end")
        self.output_box.insert("end", text + "\n")

        # If a tag is provided, apply it to the newly inserted text
        if tag is not None:
            end_index = self.output_box.index("end")
            self.output_box.tag_add(tag, start_index, end_index)
        self.output_box.see("end")
        self.output_box.config(state="disabled")

    def _on_enter_pressed(self, event):
        """
        Triggered when user presses enter on the command Entry.
        """
        self._process_command()

    def _process_command(self):
        """
        Reads the command from the Entry, displays it, and handles the logic.
        """
        global ACTIVE_SESSION

        cmd = self.command_entry.get().strip()
        if not cmd:
            return

        # Display the user's command in the output with a distinct tag
        prompt_repr = f"<[{ACTIVE_SESSION}]$ {cmd}"
        self._append_output(prompt_repr, tag="user_cmd")

        self.command_entry.delete(0, "end")

        lower_cmd = cmd.lower()
        if lower_cmd in ["help", "-h", "what"]:
            self._append_output(self.show_help(), tag="info")
            return

        if lower_cmd in ["save", "sessionsave"]:
            result = shortcut_save()
            self._append_output(result, tag="default")
            return

        if lower_cmd.startswith("sessions"):
            result = handle_sessions_command(cmd)
            self._append_output(result, tag="default")
            self._update_prompt_label()
            return

        # Otherwise handle custom or unrecognized commands
        result = self.handle_other_command(cmd)
        self._append_output(result, tag="warning")

    def show_help(self) -> str:
        """
        Return top-level help message for the shell.
        """
        return (
            f"\n{help_ascii}\n"
            "\nAvailable Commands:\n"
            "---------------------------------------------------------------\n"
            "• help                    - Show this help\n"
            "---------------------------------------------------------------\n"
            "• sessions\n"
            "• \n"
            "• similar to a virtual environment, it has a dedicated database to store loot and other\n"
            "•                  session data\n"
            "• \n"
            "• help            - Show all sessions command options, with usage shown and explained.\n"
            "• list            - List all existing sessions in a table.\n"
            "• new <name>      - Create a new session called <name>\n"
            "• start <name>    - Start an existing session by name\n"
            "• remove, rm      - Remove currently running session unless a <name> arg is given\n"
            "• suspend         - Close an active session, saving its data, to resume later \n"
            "• exit            - Close active session without saving - session = <default>\n"
            "• save            - Save all data within the current session\n"
            "• \n"
            "• Usage: sessions new <session_name> start\n"
            "• Purpose: create a new session and start it\n"
            "\n"
            "• ---------------------------------------------------------------\n"
            "• netmap\n"
            "• \n"
            "• complex tool that allows user to perform powerful and deep scans (even regularly), and uses\n"
            "•                            raw IP packets in novel ways to find loot\n"
            "• \n"
            "• netmap help              - Show doc for setting options & using netmap\n"
            "• netmap config            - Allows user to set flags and various parameters\n"
            "• netmap script show       - Show the script(s) currently set to run at scan\n"
            "• netmap options show      - Show all scanning options & their currently set values\n"
            "• netmap run               - Run an Nmap scan according to all options set\n"
            "• netmap clear             - Remove all user given values (options) currently set\n"
            "• \n"
            "• ---------------------------------------------------------------\n"
            "• \n"
            "• ---------------------------------------------------------------\n"
        )

    def handle_other_command(self, cmd: str) -> str:
        """
        For demonstration, handle 'exit' or fallback with 'unrecognized'.
        """
        lower_cmd = cmd.lower()
        if lower_cmd in ["exit", "quit"]:
            self.destroy()
            return "Exiting BruSec Shell GUI..."
        return f"Command '{cmd}' not recognized. Type 'help' to see available commands."

    def _update_prompt_label(self):
        """
        Update the prompt label to reflect the active session.
        """
        global ACTIVE_SESSION
        if ACTIVE_SESSION == "default":
            self.prompt_label.config(text="</brusec/>$")
        else:
            self.prompt_label.config(text=f"</[{ACTIVE_SESSION}]/brusec/>$")


###############################################################################
# MAIN LAUNCH
###############################################################################
if __name__ == "__main__":
    # For extra style: define a few tags in the ScrolledText widget after initialization.
    # However, in ttkbootstrap, we can do it once the window is created.

    app = BruSecShell()

    # Add a few text tags for coloring:
    # (We can only create text tags after the underlying Text widget is in place)
    app.output_box.config(state="normal")
    app.output_box.tag_config("user_cmd", foreground="#9efcfe")  # bright aqua
    app.output_box.tag_config("warning", foreground="#ffca7b")  # orange/yellow
    app.output_box.tag_config("info", foreground="#9eff9e")  # light green
    app.output_box.tag_config("default", foreground="#ffffff")  # white
    app.output_box.config(state="disabled")

    app.mainloop()
