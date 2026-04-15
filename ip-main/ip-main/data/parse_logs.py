# import os
# import re

# base_dir = os.path.dirname(__file__)

# access_log_path = r"C:\Users\Khushi Chudasama\Downloads\Main_Project\nginx\nginx\logs\access.log"
# error_log_path = r"C:\Users\Khushi Chudasama\Downloads\Main_Project\nginx\nginx\logs\error.log"
# csv_path = os.path.join(base_dir, "nginx_logs.csv")

# pattern = re.compile(
#     r'(\d+\.\d+\.\d+\.\d+).*?\[(.*?)\] "(\w+) (.*?) (HTTP/.*?)" (\d+) (\d+) ".*?" "(.*?)"'
# )

# rows = []

# with open(access_log_path, "r", encoding="utf-8") as file:
#     for line in file:
#         match = pattern.match(line)

#         if match:
#             rows.append({
#                 "ip": match.group(1),
#                 "timestamp": match.group(2),
#                 "method": match.group(3),
#                 "url": match.group(4),
#                 "http_version": match.group(5),
#                 "status": match.group(6),
#                 "size": match.group(7),
#                 "user_agent": match.group(8),
#             })


# error_pattern = re.compile(
#     r'(\d+/\d+/\d+ \d+:\d+:\d+).*?client: ([\d\.]+).*?request: "(\w+) (.*?) (HTTP/.*?)"'
# )

# error_rows = []

# with open(error_log_path, "r", encoding="utf-8") as file:
#     for line in file:       
#         match = error_pattern.search(line)

#         if match:
#             timestamp, ip, method, url, http_version = match.groups()

#             error_rows.append({
#                 "ip": ip,
#                 "timestamp": timestamp,
#                 "method": method,
#                 "url": url,
#                 "http_version": http_version,
#                 "status": 500,        # default for errors
#                 "size": 0,
#                 "user_agent": "error_log"
#             })

# print(f"Total parsed rows: {len(rows)}")

# import csv
# with open(csv_path, "w", newline="", encoding="utf-8") as file:
#     fieldnames = ['ip','timestamp','method','url','http_version','status','size','user_agent']
#     writer = csv.DictWriter(file, fieldnames=fieldnames)

#     writer.writeheader()
#     writer.writerows(rows)

# print("Logs parsed successfully")












import os
import re

base_dir = os.path.dirname(__file__)

access_log_path = r"C:\Users\Khushi Chudasama\Downloads\Main_Project\nginx\nginx\logs\access.log"
error_log_path = r"C:\Users\Khushi Chudasama\Downloads\Main_Project\nginx\nginx\logs\error.log"
csv_path = os.path.join(base_dir, "nginx_logs.csv")

pattern = re.compile(
    r'(\d+\.\d+\.\d+\.\d+).*?\[(.*?)\] "(\w+) (.*?) (HTTP/.*?)" (\d+) (\d+) ".*?" "(.*?)"'
)

rows = []

with open(access_log_path, "r", encoding="utf-8") as file:
    for line in file:
        match = pattern.match(line)

        if match:
            rows.append({
                "ip": match.group(1),
                "timestamp": match.group(2),
                "method": match.group(3),
                "url": match.group(4),
                "http_version": match.group(5),
                "status": match.group(6),
                "size": match.group(7),
                "user_agent": match.group(8),
            })


error_pattern = re.compile(
    r'(\d+/\d+/\d+ \d+:\d+:\d+).*?client: ([\d\.]+).*?request: "(\w+) (.*?) (HTTP/.*?)"'
)

error_rows = []

with open(error_log_path, "r", encoding="utf-8") as file:
    for line in file:       
        match = error_pattern.search(line)

        if match:
            timestamp, ip, method, url, http_version = match.groups()

            error_rows.append({
                "ip": ip,
                "timestamp": timestamp,
                "method": method,
                "url": url,
                "http_version": http_version,
                "status": 500,        # default for errors
                "size": 0,
                "user_agent": "error_log"
            })

print(f"Total parsed rows: {len(rows)}")

import csv
with open(csv_path, "w", newline="", encoding="utf-8") as file:
    fieldnames = ['ip','timestamp','method','url','http_version','status','size','user_agent']
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(rows)

print("Logs parsed successfully")























