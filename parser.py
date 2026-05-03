def analyze_logs(log_lines):
    total_requests = len(log_lines)
    error_count = 0
    ip_count = {}
    endpoint_count = {}

    for line in log_lines:
        parts = line.split()

        if len(parts) < 9:
            continue

        ip = parts[0]
        endpoint = parts[6]
        status = parts[8]

        # Count errors
        if status.startswith('4') or status.startswith('5'):
            error_count += 1

        # Count IPs
        ip_count[ip] = ip_count.get(ip, 0) + 1

        # Count endpoints
        endpoint_count[endpoint] = endpoint_count.get(endpoint, 0) + 1

    top_ip = max(ip_count, key=ip_count.get) if ip_count else "N/A"
    top_endpoint = max(endpoint_count, key=endpoint_count.get) if endpoint_count else "N/A"

    return {
        "total_requests": total_requests,
        "error_count": error_count,
        "top_ip": top_ip,
        "top_endpoint": top_endpoint
    }