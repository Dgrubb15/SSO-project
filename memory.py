def display_memory():
    with open("/proc/meminfo", "r") as f:
        lines = f.readlines()

    mem_info = {}
    for line in lines:
        parts = line.split(":")
        mem_info[parts[0]] = parts[1].strip()

    print("\n=== Memory Info ===")
    print("Total:", mem_info["MemTotal"])
    print("Free:", mem_info["MemFree"])
    print("Swap Total:", mem_info["SwapTotal"])
    print("Swap Free:", mem_info["SwapFree"])