import csv

N, C, S, B = 0, 1, 2, 3 


def load(path="acnh_items.csv"):
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader)  # header
        return list(reader)


def top(counts, n=5):
    """Biggest first: top n (key, value) pairs of a dict."""
    return sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:n]


items = load()



def q1():
    counts = {}
    for item in items:
        counts[item[C]] = counts.get(item[C], 0) + 1
    print("Q1: Top 5 categories")
    for cat, n in top(counts, 5):
        print(f"  {cat}: {n}")
    return counts


q1()

def q2():
    priced = []
    for item in items:
        if item[B] != "NA":
            priced.append((item[N], int(float(item[B]))))
    priced.sort(key=lambda p: p[1], reverse=True)
    print("Q2: 5 most expensive items")
    for name, price in priced[:5]:
        print(f"  {name}: {price:,}")
    return priced[:5]


q2()

def q3():
    total, count = {}, {}
    for item in items:
        if item[S] != "NA":
            total[item[C]] = total.get(item[C], 0) + float(item[S])
            count[item[C]] = count.get(item[C], 0) + 1
    avg = {c: total[c] / count[c] for c in total}
    ranked = sorted(avg.items(), key=lambda kv: kv[1], reverse=True)
    print("Q3: Average sell per category")
    for cat, a in ranked:
        print(f"  {cat}: {a:,.1f}")
    print(f"  Worth the most: {ranked[0][0]}. Worth the least: {ranked[-1][0]}.")
    return ranked


q3()