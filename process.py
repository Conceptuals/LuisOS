# process.py
import time
import threading
import random
from queue import Queue


output_queue = Queue()



process_table = {}
next_pid = 1

def create_process(name, memory_required=10, priority=1):
    global next_pid, process_table
    pid = next_pid
    next_pid += 1
    process_table[pid] = {
        "name": name,
        "state": "READY",
        "memory": memory_required,
        "priority": priority
    }
    print(f"Process {pid} ({name}) created with priority {priority}, memory {memory_required}MB")
    return pid


class Process:
    def __init__(self, name, pid):
        self.name = name
        self.pid = pid
        self.status = "running"
        self.start_time = time.time()
        self.cpu_usage = 0
        self.thread = threading.Thread(target=self.run)
        self.thread.daemon = True  # ensures threads close when program exits
        self.thread.start()

    def run(self):
        """Simulate doing work with less frequent output."""
        while self.status == "running":
            # Random CPU usage
            self.cpu_usage = random.randint(1, 25)

            # Choose random sleep to simulate work (5–10s)
            time.sleep(random.uniform(5, 10))

            # Put simulated output into the queue instead of printing directly
            if self.status == "running":
                if "sensor" in self.name:
                    msg = f"[{self.name}]: Reading sensor value {random.randint(0,100)}"
                elif "logger" in self.name:
                    msg = f"[{self.name}]: Logging system status..."
                else:
                    msg = f"[{self.name}]: Running task loop..."
                
                output_queue.put(msg)

    def terminate(self):
        self.status = "terminated"
        output_queue.put(f"Process '{self.name}' stopped.")

class ProcessManager:
    def __init__(self):
        self.processes = {}
        self.next_pid = 1

    def create_process(self, name):
        pid = self.next_pid
        self.next_pid += 1
        new_process = Process(name, pid)
        self.processes[pid] = new_process
        print(f"Started process '{name}' (PID {pid})")

    def list_processes(self):
        running = [p for p in self.processes.values() if p.status == "running"]
        if not running:
            print("No active processes.")
        else:
            print("Running processes:")
            for p in running:
                uptime = round(time.time() - p.start_time, 1)
                print(f"- {p.name} (PID {p.pid}, Uptime: {uptime}s, CPU: {p.cpu_usage}%)")

    def kill_process(self, pid):
        pid = int(pid)
        if pid in self.processes and self.processes[pid].status == "running":
            self.processes[pid].terminate()
        else:
            print(f"No running process with PID {pid}.")
