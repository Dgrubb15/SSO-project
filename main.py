import sys
import os
import io

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from security.auth import login
from monitor.processes import display_processes
from logs.logger import save_snapshot, security_alert


def main():
    role = login()

    if role is None:
        print("Exiting system...")
        return

    print("\nWelcome to Secure System Observer")
    print("Role:", role)

    username = role  # simple placeholder (you can improve later)

    # capture process output
    buffer = io.StringIO()
    old_stdout = sys.stdout
    sys.stdout = buffer

    display_processes()

    sys.stdout = old_stdout
    process_output = buffer.getvalue()

    print(process_output)

    # SAVE SNAPSHOT
    save_snapshot(process_output, username, role)

    # 🔐 RBAC DEMO ACTIONS

    print("\nAttempting restricted action: delete logs")

    if role != "admin":
        print("ACCESS DENIED")

        security_alert(
            "Attempted to delete logs without permission",
            username
        )
    else:
        print("Access granted: log deletion allowed")


if __name__ == "__main__":
    main()