import datetime
import pathlib
import feedparser

FEED = "https://gaurav2002.substack.com/feed"
out = pathlib.Path("_posts")
out.mkdir(exist_ok=True)

for e in feedparser.parse(FEED).entries:
    d = datetime.datetime(*e.published_parsed[:6])
    slug = e.link.rstrip("/").split("/")[-1].split("?")[0]
    f = out / f"{d:%Y-%m-%d}-{slug}.md"
    if f.exists():          # never overwrite posts you've already edited
        continue
    body = e.content[0].value if e.get("content") else e.get("summary", "")
    title = e.title.replace('"', '\\"')
    f.write_text(
        f'---\ntitle: "{title}"\ndate: {d:%Y-%m-%d}\n'
        f'permalink: /posts/{d:%Y}/{slug}/\ntags:\n  - substack\n---\n\n'
        f'*Originally published on [Substack]({e.link}).*\n\n'
        f'{{% raw %}}\n{body}\n{{% endraw %}}\n',
        encoding="utf-8",
    )
    print("added", f.name)
