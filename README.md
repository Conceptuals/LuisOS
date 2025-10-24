LuisOS is a Python-based mini operating system simulator that models core OS functionalities, such as:
  -File system management
  -Process scheduling
  -Memory management
  -Command-line and web-based shell interfaces (web-based shell still WIP)

This project was built to understand the fundamentals of operating systems such as process control, scheduling algorithms, and resource management, all simulated in python

Features:
  File System:
  file create <name> — create a new file
  file write <name> <content> — write text to a file
  file read <name> — display file contents
  file delete <name> — remove a file
  file ls — list all files

  Process Management:
  proc create <name> [mem] [priority] — create a simulated process
  proc ps — display active processes
  proc kill <pid> — terminate a process
  proc schedule — run a priority-based scheduler
  proc mem — view memory usage statistics

  Memory Management:
  Able to simulate allocation and freeing of memory blocks
  Displays memory availability

Technologies Used:
  -Python3
  -Flask (for the web shell UI still WIP)
  -Threading, for background system output
  -Object-Oriented Design, modular system components
  
