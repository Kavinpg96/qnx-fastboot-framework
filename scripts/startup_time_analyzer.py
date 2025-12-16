import re

def extract_boot_time(file):
    with open(file, 'r') as f:
        data = f.read()

    match = re.search(r'startup-end:\s+([\d.]+)\s+seconds', data)
    return float(match.group(1)) if match else None

before = extract_boot_time("qnx_logs/bootlog_before.txt")
after = extract_boot_time("qnx_logs/bootlog_after.txt")

print("QNX FastBoot Analysis")
print("---------------------")
print(f"Boot Time Before Optimization : {before} seconds")
print(f"Boot Time After Optimization  : {after} seconds")
print(f"Improvement                   : {before - after:.2f} seconds")
