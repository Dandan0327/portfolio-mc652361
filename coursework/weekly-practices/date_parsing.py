from datetime import datetime

n = int(input())
iso = us = fail = 0
for _ in range(n):
    s = input().strip()
    try:
        datetime.strptime(s, "%Y-%m-%d_%H:%M")
        iso += 1
    except ValueError:
        try:
            datetime.strptime(s, "%m/%d/%Y_%H:%M")
            us += 1
        except ValueError:
            fail += 1
print(f"ISO {iso}")
print(f"US {us}")
print(f"FAIL {fail}")
