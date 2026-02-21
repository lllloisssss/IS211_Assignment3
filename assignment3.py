import argparse
import urllib.request
import csv
import re
from collections import Counter
from datetime import datetime


def download_file(url, filename):
    urllib.request.urlretrieve(url, filename)


def load_rows(filename):
    rows = []
    with open(filename, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) >= 5:
                rows.append(row)
    return rows


def is_image(path):
    return re.search(r"\.(jpg|gif|png)$", path.strip(), re.IGNORECASE)


def detect_browser(user_agent):
    ua = user_agent.lower()

    # Order matters: Chrome includes Safari sometimes
    if "chrome" in ua:
        return "Chrome"
    elif "firefox" in ua:
        return "Firefox"
    elif "msie" in ua or "trident" in ua:
        return "Internet Explorer"
    elif "safari" in ua:
        return "Safari"
    else:
        return "Other"


def main():

    # ---- get URL argument ----
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    args = parser.parse_args()

    # ---- download csv ----
    filename = "weblog.csv"
    download_file(args.url, filename)

    # ---- read csv ----
    rows = load_rows(filename)
    total_requests = len(rows)

    # ---- PART 3: image percentage ----
    image_hits = 0
    for row in rows:
        if is_image(row[0]):
            image_hits += 1

    percent = (image_hits / total_requests) * 100
    print(f"Image requests account for {percent:.2f}% of all requests")

    # ---- PART 4: most popular browser ----
    browser_counts = Counter()

    for row in rows:
        browser = detect_browser(row[2])
        browser_counts[browser] += 1

    print("Most popular browser:", browser_counts.most_common(1)[0][0])

    # ---- EXTRA CREDIT: hits per hour ----
    hour_counts = Counter()

    for row in rows:
        dt = datetime.strptime(row[1].strip(), "%Y-%m-%d %H:%M:%S")
        hour_counts[dt.hour] += 1

    for hour, hits in hour_counts.most_common():
        print(f"Hour {hour:02d} has {hits} hits")


if __name__ == "__main__":
    main()