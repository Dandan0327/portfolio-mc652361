import sys
import numpy as np

def main():
    data = sys.stdin.read().split()
    it = iter(data)
    n = int(next(it)); m = int(next(it))
    pass_at = float(next(it))

    arr = np.empty((n, m))
    for i in range(n):
        for j in range(m):
            tok = next(it)
            if tok == "NA":    arr[i, j] = np.nan
            elif tok == "INF": arr[i, j] = np.inf
            elif tok == "-INF": arr[i, j] = -np.inf
            else:              arr[i, j] = float(tok)

    nan_count = int(np.isnan(arr).sum())
    posinf_count = int((arr == np.inf).sum())
    neginf_count = int((arr == -np.inf).sum())

    fin = np.isfinite(arr)
    pass_count   = int((fin & (arr >= pass_at)).sum())
    review_count = int((fin & (arr < pass_at)).sum())

    labels = np.where(fin, np.where(arr >= pass_at, "pass", "review"), "invalid")

    def fmt(x):
        s = f"{x:.2f}"
        return "0.00" if s == "-0.00" else s

    means = []
    for j in range(m):
        col = arr[:, j]
        f = col[np.isfinite(col)]
        means.append(fmt(f.mean()) if f.size else "NA")

    out = " ".join([
        f"nan_count {nan_count} posinf_count {posinf_count} neginf_count {neginf_count}",
        f"pass_count {pass_count} review_count {review_count}",
        "labels " + " ".join(labels.ravel()),
        "column_means " + " ".join(means),
    ])
    print(out)

if __name__ == "__main__":
    main()
