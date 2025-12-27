

""""

#TODO: Auto-Focus on Command Entry

    Goal: When the app launches, the user can immediately
          type commands without clicking on the Entry box. And after submitting command,
          keep the focus in the Entry box for any following commands (unless user clicks out of box).


#TODO: Fix the keyboard actions inside the prompt Entry box

    Goal: When the app opens, our auto-focus will put the user inside the prompt Entry box for input.
          When the user's cursor is in the Entry box, certain keys will change function. I want user to
          be able to use 'ENTER' to break for new line, without it sending the input. Make 'CMD + ENTER' send
          users input just as if they were clicking the send button.
          If we can make ctrl + Z undo any last changes that would be great too.


#TODO: Colorful, Syntax-Highlighted Output

    Goal: Give the shell more “bash-like” (better yet zsh-oh-my) color usage.
    For example:
        Session name or bracketed text in one color
        Main Commands (like sessions) in another color
        Sub-commands (like start, new) in yet another color
        Output messages in different colors for success, error, or info

#TODO: Integrate a Real Database (PostgreSQL or Other)

    Goal: Replace the current in-memory SESSIONS_DB with actual DB queries.
    Use either psycopg2 (synchronous) or asyncpg (asynchronous), or any other DB adapter.
    Consider using supabase.

#TODO: Add More Windows / Views

    Goal: Provide side panels, logs, or multi-page interfaces.
    Use ttk.Notebook or child windows (tk.Toplevel) to organize the interface.

#TODO: Additional Commands

    Goal: Expand functionality beyond sessions.
    Add scanning/auxiliary commands and integrate real logic for tasks like port scanning, vulnerability scanning, etc.

#TODO: Additional Commands

    Goal: Expand functionality beyond sessions.
    Add scanning/auxiliary commands and integrate real logic for tasks like port scanning, vulnerability scanning, etc.


"""