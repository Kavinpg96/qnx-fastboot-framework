def parse_startup_services(log_file):
    services = []
    with open(log_file) as f:
        for line in f:
            if line.startswith("starting"):
                services.append(line.strip())
    return services

services = parse_startup_services("qnx_logs/bootlog_before.txt")

print("Detected Startup Services:")
for svc in services:
    print("-", svc)
