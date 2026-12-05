c = int(input())
customers = []
for _ in range(c):
    parts = input().split()
    customer_id = parts[0]
    k = int(parts[1])
    amounts = list(map(int, input().split()))
    total = sum(amounts)
    max_order = max(amounts)
    count = len(amounts)
    if total >= 5000:
        segment = "vip"
    elif total >= 1000:
        segment = "regular"
    else:
        segment = "small"
    customers.append((customer_id, total, max_order, count, segment))

customers.sort(key=lambda x: (-x[1], x[0]))

for cust in customers:
    print(f"{cust[0]} {cust[1]} {cust[2]} {cust[3]} {cust[4]}")
