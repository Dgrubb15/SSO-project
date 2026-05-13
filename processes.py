import os

def get_processes():
    processes = []

    for pid in os.listdir("/proc"):
        if pid.isdigit():
            try:
                with open(f"/proc/{pid}/stat", "r") as f:
                    data = f.read().split()

                    processes.append({
                        "pid": pid,
                        "name": data[1].strip("()"),
                        "state": data[2]
                    })

            except:
                continue

    return processes


def display_processes(limit=10):
    processes = get_processes()

    print("\n=== Active Processes ===")
    print("PID\tSTATE\tNAME")
    print("----------------------")

    for p in processes[:limit]:
        print(f"{p['pid']}\t{p['state']}\t{p['name']}")