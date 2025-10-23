# scheduler.py
from process import process_table

def schedule_next():
    if not process_table:
        print("No processes to schedule.")
        return None

    # Sort processes by priority (higher = more important)
    sorted_processes = sorted(process_table.items(), key=lambda x: x[1]["priority"], reverse=True)

    # Pick the highest priority READY process
    for pid, p in sorted_processes:
        if p["state"] == "READY":
            p["state"] = "RUNNING"
            print(f"🏁 Running PID {pid} ({p['name']}) with priority {p['priority']}")
            return pid
    print("No READY processes available.")
    return None

def show_processes():
    if not process_table:
        print("(no processes)")
        return
    print("PID | Name | State | Priority | Memory")
    print("-----------------------------------------")
    for pid, p in process_table.items():
        print(f"{pid:<3} | {p['name']:<12} | {p['state']:<8} | {p['priority']:<8} | {p['memory']}MB")
