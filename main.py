# main.py
from filesystem import FileSystem
from process import ProcessManager, output_queue, create_process, process_table
from memory import allocate_memory, free_memory, get_memory_status
from scheduler import schedule_next, show_processes
import time
import threading

def show_help(): #When help is called on the OS
    print("\n==== LuisOS Command Refernce ====\n")

    print("help - Show this help menu")
    print("time - Show current system time")
    print("exit - Quit the OS simulator\n")
    
    print("📁 FILE SYSTEM COMMANDS")
    print("file create <filename>              - creates new file")
    print("file write  <filename> <content>    - writes to existing file")
    print("file read   <filename>              - ouputs text from existing file")
    print("file delete <filename>              - deletes existing file")
    print("file ls                             - list existing files\n")

    print("⚙️ PROCESS MANAGEMENT COMMANDS")
    print("proc create <name> [mem] [priority] - Create a new process with optional memory (Max is 250MB) and priority (1-5)")
    print("proc ps                             - Show all processes with their PID, name, state, memory, and priority")
    print("proc schedule                       - Run the scheduler to pick the next process (priority-based)")
    print("proc kill <pid>                     - Kill a process by PID number")
    print("proc mem                            - Show total memory usage vs available memory\n")



def main():
    print("Welcome to LuisOS Simulator v0.1") #starting prompt
    fs = FileSystem() #variable for the files
    pm = ProcessManager() #variable for the processes


    def background_output():
        #printing process messages without interrupting user input.
        while True:
            if not output_queue.empty():
                msg = output_queue.get()
                print(f"\n{msg}")  # prints on a new line
                print("> ", end="", flush=True) 
            time.sleep(0.5)

    # Start the background output thread
    threading.Thread(target=background_output, daemon=True).start()

    while True: #everything in the Operating System
        command = input("> ").strip().lower()

        if command == "help":
            show_help()
        elif command == "time":
            print("System time:", time.ctime())
        elif command == "exit":
            print("Shutting down...")
            break
        elif command == "":
            continue
        
        #File commands below
        elif command.startswith("file create "):
            filename = command.split(" ", 2)[2]
            fs.create_file(filename)
        elif command.startswith("file write "): #writes text into the file mentioned
            parts = command.split(" ", 3)
            if len(parts) < 4:
                print("Usage: file write <filename> <content>")
            else:
                _, _, filename, content = parts
                fs.write_file(filename, content)
        elif command.startswith("file read "):
            filename = command.split(" ", 2)[2]
            fs.read_file(filename)
        elif command.startswith("file delete "):
            filename = command.split(" ", 2)[2]
            fs.delete_file(filename)
        elif command == "file ls":
            fs.list_files()

        #Process commands below
        elif command.startswith("proc create "): #creates a process with its memory capacity and PID
            parts = command.split()
            if len(parts) < 3:
                print("Usage: proc create <name> [memory] [priority]")
            else:
                name = parts[2]
                memory = int(parts[3]) if len(parts) > 3 else 10
                priority = int(parts[4]) if len(parts) > 4 else 1
                if allocate_memory(memory):
                    create_process(name, memory, priority)
        elif command == "proc ps":
            show_processes()
        elif command == "proc schedule":
            schedule_next()
        elif command == "proc mem": #shows memory of process
            print(get_memory_status())
        elif command.startswith("proc kill "): #deletes process using its PID
            _, _, pid_str = command.split(" ", 2)
            if pid_str.isdigit():
                pid = int(pid_str)
                if pid in process_table:
                    free_memory(process_table[pid]["memory"])
                    del process_table[pid]
                    print(f"Process {pid} killed.")
                else:
                    print("Invalid PID.")

        #If anything wrong is typed:
        else:
            print(f"Unknown command: {command}")
        

if __name__ == "__main__":
    main()
