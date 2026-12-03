import json
import os
import subprocess
from pathlib import Path
from urllib.parse import urlencode


def badge(label, value, color, icon, label_width):
    number = f"{value:,}"
    label_x = 34 + 10 * len(number) + 6
    width = label_x + label_width + 12
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="34" viewBox="0 0 {width} 34" role="img">
  <title>{number} {label}</title>
  <rect x=".5" y=".5" width="{width - 1}" height="33" rx="8" fill="#121b28" stroke="#39495d"/>
  <g transform="translate(10 8)" fill="none" stroke="{color}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
  <text x="34" y="22" font-family="DejaVu Sans Mono,monospace" font-size="16" font-weight="700" fill="#a6f3df">{number}</text>
  <text x="{label_x}" y="22" font-family="Arial,Helvetica,sans-serif" font-size="14" font-weight="bold" fill="{color}">{label}</text>
</svg>
'''


owner = os.environ["GITHUB_REPOSITORY_OWNER"]
pages = subprocess.check_output(
    ["gh", "api", "--paginate", "--slurp", f"users/{owner}/repos?type=owner&per_page=100"],
    text=True,
)
repos = [repo for page in json.loads(pages) for repo in page if not repo["private"] and not repo["fork"]]
stars = sum(repo["stargazers_count"] for repo in repos)
forks = sum(repo["forks_count"] for repo in repos)

readme = Path("README.md")
content = readme.read_text(encoding="utf-8")
start, end = "<!-- stats:start -->", "<!-- stats:end -->"
if content.count(start) != 1 or content.count(end) != 1 or content.index(end) < content.index(start):
    raise ValueError("README.md must contain one ordered pair of stats markers")

before = content.split(start, 1)[0]
after = content.split(end, 1)[1]
stats_dir = Path("media/stats")
stats_dir.mkdir(parents=True, exist_ok=True)
source_list = f"https://github.com/{owner}?tab=repositories&type=source"
fork_search = urlencode({"q": f"user:{owner} is:public fork:false", "type": "repositories", "s": "forks", "o": "desc"})
star = '<path d="m9 1.3 2.3 4.8 5.3.8-3.8 3.7.9 5.3L9 13.4l-4.7 2.5.9-5.3-3.8-3.7 5.3-.8Z"/>'
fork = '<circle cx="4.5" cy="3.5" r="2"/><circle cx="13.5" cy="3.5" r="2"/><circle cx="9" cy="14.5" r="2"/><path d="M4.5 5.5v1c0 3 4.5 2 4.5 5v1m4.5-7v1c0 3-4.5 2-4.5 5"/>'
book = '<path d="M4 2h10.5v14H5a2 2 0 0 1-2-2V4a2 2 0 0 1 1-2Zm-.7 11.5c.4-.9 1-1.3 2.1-1.3h9.1M6 2v6l1.5-1L9 8V2"/>'
metrics = [
    ("stars", stars, "stars", "#ffd479", star, 32, source_list + "&sort=stargazers"),
    ("forks", forks, "forks", "#cfb2ff", fork, 32, "https://github.com/search?" + fork_search),
    ("repos", len(repos), "public repos", "#b6cfee", book, 83, source_list),
]
links = []
for key, value, label, color, icon, label_width, url in metrics:
    path = stats_dir / f"{key}.svg"
    svg = badge(label, value, color, icon, label_width)
    if not path.exists() or path.read_text(encoding="utf-8") != svg:
        path.write_text(svg, encoding="utf-8")
    alt = f"{value:,} {label}" + (", excluding forks" if key == "repos" else "")
    image = f"https://raw.githubusercontent.com/{owner}/{owner}/HEAD/{path.as_posix()}?count={value}"
    links.append(f"[![{alt}]({image})]({url})")

updated = f"{before}{start}\n{' '.join(links)}\n{end}{after}"
if content != updated:
    readme.write_text(updated, encoding="utf-8")
print(f"{stars:,} stars and {forks:,} forks across {len(repos):,} public, non-fork repositories.")
