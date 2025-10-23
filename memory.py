# memory.py
TOTAL_MEMORY = 256  # Simulated total memory in MB
used_memory = 0

def allocate_memory(size):
    global used_memory
    if used_memory + size > TOTAL_MEMORY:
        print("❌ Memory allocation failed — not enough memory!")
        return False
    used_memory += size
    print(f"✅ Allocated {size}MB (used: {used_memory}/{TOTAL_MEMORY}MB)")
    return True

def free_memory(size):
    global used_memory
    used_memory = max(0, used_memory - size)
    print(f"🧹 Freed {size}MB (used: {used_memory}/{TOTAL_MEMORY}MB)")

def get_memory_status():
    return f"Memory Used: {used_memory}/{TOTAL_MEMORY}MB"
