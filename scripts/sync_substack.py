import datetime
import pathlib
import sys
import urllib.request
import feedparser

FEED = "https://gaurav2002.substack.com/feed"
out = pathlib.Path("_posts")
out.mkdir(exist_ok=True)

req = urllib.request.Request(
    FEED,
    headers={
        "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    },
)
try:
    data = urllib.request.urlopen(req, timeout=30).read()
except Exception as ex:
    sys.exit(f"Could not fetch feed: {ex}")

feed = feedparser.parse(data)
print("entries found:", len(feed.entries))
if not feed.entries:
    sys.exit("Feed returned no entries")

for e in feed.entries:
    d = datetime.datetime(*e.published_parsed[:6])
    slug = e.link.rstrip("/").split("/")[-1].split("?")[0]
    f = out / f"{d:%Y-%m-%d}-{slug}.md"
    if f.exists():
        continue
    body = e.content[0].value if e.get("content") else e.get("summary", "")
    title = e.title.strip().replace('"', '\\"')
    f.write_text(
        f'---\ntitle: "{title}"\ndate: {d:%Y-%m-%d}\n'
        f'permalink: /posts/{d:%Y}/{slug}/\ntags:\n  - substack\n---\n\n'
        f'*Originally published on [Substack]({e.link}).*\n\n'
        f'{{% raw %}}\n{body}\n{{% endraw %}}\n',
        encoding="utf-8",
    )
    print("added", f.name)
