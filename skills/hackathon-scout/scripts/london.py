"""Prints every event on London Hackathons: date | name | link.

Nothing is filtered. Meetups and writing sessions are in the
list too, so check what an event is before you score it.

It reads one page, https://londonhackathons.com, whose event
list is embedded as JSON-LD.
"""
import json
import re
import urllib.request

URL = "https://londonhackathons.com"
PATTERN = r'<script type="application/ld\+json">(.*?)</script>'

request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
html = urllib.request.urlopen(request, timeout=30).read().decode("utf-8")

for block in re.findall(PATTERN, html, re.S):
    data = json.loads(block)
    if data.get("@type") == "CollectionPage":
        for item in data["mainEntity"]["itemListElement"]:
            event = item["item"]
            print(event["startDate"][:10], event["name"], event["url"], sep=" | ")
