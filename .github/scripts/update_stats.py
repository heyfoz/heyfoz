import json
import os
import subprocess
from pathlib import Path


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
line = (
    f"**{stars:,} stars** · **{forks:,} forks** across "
    f"[{len(repos):,} public, non-fork repositories](https://github.com/{owner}?tab=repositories&type=source)."
)
updated = f"{before}{start}\n{line}\n{end}{after}"
if content != updated:
    readme.write_text(updated, encoding="utf-8")
print(line)
