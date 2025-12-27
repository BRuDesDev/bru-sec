import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
import ttkbootstrap as ttkb
from datetime import datetime
from ascii_art import brusec_3d, help_ascii, sessions_ascii
from tabulate import tabulate

OUTPUT_FONT_SIZE = 12

###############################################################################
# DATA / DATABASE STUBS
###############################################################################
# TODO: Setup a real database for sessions and loot

SESSIONS_DB = {
    "default": {
        "id": 0,
        "name": "default",
        "creation_date": datetime.now().strftime("%m-%d-%Y %H:%M:%S"),
        "has_loot": False
    }
}

ACTIVE_SESSION = "default"


###############################################################################
# SESSION COMMANDS
###############################################################################
def sessions_help():
    help_text = (
        "\n\n"
        f"{sessions_ascii}"
        " \n"
        "---------------------------------------------------------------\n"
        "• \n"
        "• similar to a virtual environment; it has a dedicated \n"
        "•         database to store loot and other session data\n"
        "• \n"
        "• sessions help           - Show the below commands for session management\n"
        "• sessions list           - List all existing sessions\n"
        "• sessions new <name>     - Create a new session called <name>\n"
        "• sessions start <name>   - Start an existing session by name\n"
        "• sessions remove, rm     - Remove currently existing sessions\n"
        "• sessions suspend        - Save all data, and close an active session\n"
        "• sessions exit           - Exit active session without saving\n"
        "• sessions save <name>    - Save all current data under its name\n"
        "• \n"
        "• Usage: sessions new <session_name> start\n"
        "• Purpose: create a new session and start it in one line\n"
        "\n"
        "---------------------------------------------------------------\n"
    )
    return help_text


def list_sessions():
    """
    Returns a string containing a nicely formatted ASCII table of sessions.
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
        "up": "*" if session_name == ACTIVE_SESSION else " ",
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
    global ACTIVE_SESSION  # Pull in the correct value outside of scope

    #  Split the user's commands into a list of single word commands
    parts = command_line.split()
    # If num of keywords == 1 then user is missing another command after 'sessions'
    if len(parts) < 2:
        return "Invalid sessions command. Try 'sessions help'."

    # We know we at least have a subcmd
    subcmd = parts[1].lower()  # Make user's entry lowercase
    if subcmd == "help":
        return sessions_help()  # Subcmd is equal to 'help', so show sessions help.
    elif subcmd == "list":
        return list_sessions()  # Subcmd is equal to 'list', so list existing sessions.
    elif subcmd == "new":
        # If number of keywords is only 2, this means user passed: 'sessions new' without an arg
        if len(parts) < 3:
            # Remind user how the 'new' keyword is used
            return "Usage: sessions new <session_name>."
        # If the num of words == 4, meaning the user is more than likely trying to combine commands
        elif len(parts) == 4:
            # grab the fourth word in user's input, and convert it to lowercase
            subsubcmd = parts[3].lower()
            # Only commands able to be stacked with 'sessions new' making a 4 word command:
            # If the subsubcmd == 'start' or 'run'
            if subsubcmd in ["start", "run"]:
                # Return both functions
                return create_new_session(parts[2]) and start_session(parts[2])
            else:
                return "Usage: sessions new <session_name> start"
        # The num of words in cmd == 3, return function to create new session
        return create_new_session(parts[2])
    elif subcmd in ["remove", "rm"]:
        if len(parts) < 3:  # Only 2 words in command, missing arg?
            return "Usage: sessions remove <session_name>"
        return remove_session(parts[2])
    elif subcmd == "start":
        if len(parts) < 3:  # Only 2 words in command, missing arg?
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
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.title("BRuSEC Shell")
        self.geometry("900x600")

        # Setting a ttkbootstrap style
        self.style.theme_use("superhero")

        # Build the GUI
        self._build_menu()
        self._build_main_area()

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

    def _build_main_area(self):
        """
        Create the main ScrolledText output area and the bottom Entry prompt.
        """
        # Frame for output
        output_frame = ttk.Frame(self)  # Create the new frame object
        output_frame.pack(fill="both", expand=True, padx=5, pady=5)
        self.output_box = ScrolledText(output_frame, wrap="word", font=("Courier New", OUTPUT_FONT_SIZE))
        self.output_box.pack(fill="both", expand=True)
        # Make it read-only by default
        self.output_box.config(state="disabled")

        # Frame for the prompt
        prompt_frame = ttk.Frame(self)
        prompt_frame.pack(fill="x", padx=5, pady=5)

        self.prompt_label = ttk.Label(prompt_frame, text="<[/brusec]$")  # optionally style="primary.Inverse.TLabel
        self.prompt_label.pack(side="left", padx=(0, 5))

        self.command_entry = ttk.Entry(prompt_frame, width=80)
        self.command_entry.pack(side="left", fill="x", expand=True)
        self.command_entry.bind("<Return>", self._on_enter_pressed)

        # Button to submit the command (optional)
        submit_button = ttk.Button(prompt_frame, text="Send", command=self._process_command)
        submit_button.pack(side="left", padx=5)

    def _display_welcome(self):
        """
        Print initial ASCII art and welcome message in the output box.
        """
        ascii_art = f" {brusec_3d} "
        welcome_text = (f"{ascii_art}\n"
                        "Welcome to the BRuSEC Shell! Let's do something fun!\n"
                        "Type 'help' to see available commands.\n\n")
        self._append_output(welcome_text)

    def _append_output(self, text: str):
        """
        Append text to the ScrolledText output box (making it temporarily writable).
        """
        self.output_box.config(state="normal")
        self.output_box.insert("end", text + "\n")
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

        #  Get and clean the user's input
        cmd = self.command_entry.get().strip()
        #  If the user presses enter with nothing at prompt
        if not cmd:
            return

        # Display the user's command
        prompt_repr = f"<[{ACTIVE_SESSION}]$ {cmd}"
        self._append_output(prompt_repr)

        # Clear entry
        self.command_entry.delete(0, "end")

        # Check special built-ins
        lower_cmd = cmd.lower()
        if lower_cmd in ["help", "-h", "what"]:
            self._append_output(self.show_help())
            return

        if lower_cmd in ["save", "sessionsave"]:
            result = shortcut_save()
            self._append_output(result)
            return

        # Check "sessions" commands
        if lower_cmd.startswith("sessions"):
            result = handle_sessions_command(cmd)
            self._append_output(result)
            # Update the prompt label if active session changed
            self._update_prompt_label()
            return

        # Otherwise handle any custom or unrecognized commands
        result = self.handle_other_command(cmd)
        self._append_output(result)

    def show_help(self) -> str:
        """
        Return top-level help message for the shell.
        """
        return (
            f'\n {help_ascii} \n'
            '\nAvailable Commands:\n'
            '---------------------------------------------------------------\n'
            '• help                    - Show this help\n'
            '---------------------------------------------------------------\n'
            '• sessions\n'
            '• \n'
            '• similar to a virtual environment, it has a dedicated database to store loot and other\n'
            '•                  session data\n'
            '• \n'
            '• help            - Show all sessions command options, with usage shown and explained.\n'
            '• list            - List all existing sessions in a table.\n'
            '• new <name>      - Create a new session called <name>\n'
            '• start <name>    - Start an existing session by name\n'
            '• remove, rm      - Remove currently running session unless a <name> arg is given\n'
            '• suspend         - Close an active session, saving it\'s data, to resume later \n'
            '• exit            - Close active session without saving - session = <default>\n'
            '• save            - Save all data within the current session\n'
            '• \n'
            '• Usage: sessions new <session_name> start\n'
            '• Purpose: create a new session and start it\n'
            '\n'
            '• ---------------------------------------------------------------\n'
            '• netmap\n'
            '• \n'
            '• complex tool that allows user to perform powerful and deep scans (even regularly), and uses\n'
            '•                            raw IP packets in novel ways to find loot\n'
            '• \n'
            '• netmap help              - Show doc for setting options & using netmap\n'
            '• netmap config            - Allows user to set flags and various parameters\n'
            '• netmap script show       - Show the script(s) currently set to run at scan\n'
            '• netmap options show      - Show all scanning options & their currently set values\n'
            '• netmap run               - Run an Nmap scan according to all options set\n'
            '• netmap clear             - Remove all user given values (options) currently set\n'
            '• \n'
            '• ---------------------------------------------------------------\n'
            '• \n'
            '• ---------------------------------------------------------------\n'

        )

    def handle_other_command(self, cmd: str) -> str:
        """
        For demonstration, handle 'exit' or fallback with 'unrecognized'.
        """
        lower_cmd = cmd.lower()
        if lower_cmd in ["exit", "quit"]:
            self.destroy()  # Close the GUI
            return "Exiting BruSec Shell GUI..."
        return f"Command '{cmd}' not recognized. Type 'help' to see available commands."

    def _update_prompt_label(self):
        global ACTIVE_SESSION
        # If session is default, label is '</brusec/>$'
        if ACTIVE_SESSION == "default":
            self.prompt_label.config(text="</brusec/>$")
        else:
            # e.g. '<[session2]/brusec/>$'
            self.prompt_label.config(text=f"</[{ACTIVE_SESSION}]/brusec/>$")


###############################################################################
# MAIN LAUNCH
###############################################################################
if __name__ == "__main__":
    app = BruSecShell()
    app.mainloop()
