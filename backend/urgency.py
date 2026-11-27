# Sorts help requests so the most urgent appear first.

URGENCY_ORDER = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}

def sort_requests(requests):
    # BUG: sorts in the wrong direction - Low shows first, Critical last
    return sorted(requests, key=lambda r: URGENCY_ORDER[r["urgency"]], reverse=True)


def count_by_urgency(requests):
    counts = {}
    for r in requests:
        # BUG: crashes (KeyError) the first time a new urgency level is seen
        counts[r["urgency"]] = counts.get(r["urgency"], 0) + 1
    return counts


if __name__ == "__main__":
    demo = [
        {"id": 1, "urgency": "Low"},
        {"id": 2, "urgency": "Critical"},
        {"id": 3, "urgency": "Medium"},
    ]
    print("Sorted:", [r["id"] for r in sort_requests(demo)])   # expected: [2, 3, 1]
    print("Counts:", count_by_urgency(demo))                   # expected: {'Low': 1, 'Critical': 1, 'Medium': 1}
