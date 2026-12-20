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




def q4():
    ratios = []
    for item in items:
        if item[S] != "NA" and item[B] != "NA" and float(item[B]) > 0:
            ratios.append(float(item[S]) / float(item[B]))
    quarter = sum(1 for r in ratios if abs(r - 0.25) < 0.005)
    mean = sum(ratios) / len(ratios)
    print("Q4: sell / buy")
    print(f"  Items with both: {len(ratios):,}")
    print(f"  Min {min(ratios):.2f}, max {max(ratios):.2f}, mean {mean:.2f}")
    print(f"  Ratio is 0.25: {quarter:,} ({quarter / len(ratios):.1%})")
   
    print("  Comment: sell = buy / 4, so buy-then-sell loses 75%.")
    print("  The designer chose this so players cannot get infinite money")
    print("  and must earn bells by fishing, catching bugs and so on.")
    return mean, quarter, len(ratios)




def q5():
    na = {}
    for item in items:
        if item[B] == "NA":
            na[item[C]] = na.get(item[C], 0) + 1
    print("Q5: Which categories have the most items the shop does not sell?")
    for cat, n in top(na, 3):
        print(f"  {cat}: {n}")
    return top(na, 3)



print("=" * 44)
counts = q1()
print()
expensive = q2()
print()
ranked = q3()
print()
mean, quarter, both = q4()
print()
na_top = q5()
print()
print("=" * 44)
print("SUMMARY: ACNH game economy")
print("=" * 44)
print(f"Items:              {len(items):,}")
print(f"Categories:         {len(counts)}")
print(f"Biggest category:   {top(counts, 1)[0][0]} ({top(counts, 1)[0][1]:,})")
print(f"Most expensive:     {expensive[0][0]} ({expensive[0][1]:,})")
print(f"Best category:      {ranked[0][0]} (avg sell {ranked[0][1]:,.0f})")
print(f"Worst category:     {ranked[-1][0]} (avg sell {ranked[-1][1]:,.0f})")
print(f"Rule:               sell = buy / 4 ({quarter / both:.1%} of items)")
print(f"Most unbuyable:     {na_top[0][0]} ({na_top[0][1]})")
print("=" * 44)