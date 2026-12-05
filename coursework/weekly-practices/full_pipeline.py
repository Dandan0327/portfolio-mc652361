import sys

def map_drink(s):
    s = s.strip('_').strip().lower()
    return {'tea': 'Tea', 'coffee': 'Coffee', 'latte': 'Latte', 'juice': 'Juice'}.get(s, 'UNMAPPED')

def map_size(s):
    s = s.strip('_').strip().lower()
    return {'s': 'Small', 'small': 'Small',
            'med': 'Medium', 'medium': 'Medium', 'm': 'Medium',
            'l': 'Large', 'large': 'Large'}.get(s, 'UNMAPPED')

def clean_amount(s):
    s = s.replace('MOP', '').replace('_', '').strip()
    try:
        return float(s)
    except:
        return None

def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    idx = 1
    rows_raw = n
    completed_rows = 0
    seen = set()
    duplicate_removed = 0
    clean_rows = []
    for _ in range(n):
        oid = data[idx]; st = data[idx+1]; drink = data[idx+2]
        size = data[idx+3]; amt = data[idx+4]; wait = data[idx+5]
        idx += 6
        if st != 'completed':
            continue
        completed_rows += 1
        if oid in seen:
            duplicate_removed += 1
            continue
        seen.add(oid)
        clean_rows.append((drink, size, amt, wait))

    unmapped_drink = sum(1 for d,_,_,_ in clean_rows if map_drink(d) == 'UNMAPPED')
    unmapped_size  = sum(1 for _,s,_,_ in clean_rows if map_size(s) == 'UNMAPPED')

    amount_failures = 0
    revenue = 0.0
    waits = []
    for d, s, a, w in clean_rows:
        v = clean_amount(a)
        if v is None:
            amount_failures += 1
        else:
            revenue += v
        ws = w.strip()
        if ws == '_':
            continue
        try:
            wv = float(ws)
            if wv >= 0:
                waits.append(wv)
        except:
            pass

    valid_waits = len(waits)
    mean = 'NA' if valid_waits == 0 else f"{sum(waits)/valid_waits:.2f}"

    if revenue == int(revenue):
        revenue = int(revenue)

    print(f"rows_raw {rows_raw}")
    print(f"completed_rows {completed_rows}")
    print(f"duplicate_removed {duplicate_removed}")
    print(f"clean_rows {len(clean_rows)}")
    print(f"unmapped_drink {unmapped_drink}")
    print(f"unmapped_size {unmapped_size}")
    print(f"amount_failures {amount_failures}")
    print(f"revenue {revenue}")
    print(f"valid_waits {valid_waits}")
    print(f"mean_valid_wait {mean}")

main()
