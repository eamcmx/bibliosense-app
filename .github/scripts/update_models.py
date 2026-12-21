"""Keep the Claude entries of catalog/models.json on Anthropic's current models.

Reads Anthropic's public models page, takes the ids in its "Claude API ID" row,
and moves each family forward when a newer version is listed. Older versions stay
as fixed picks. A page that cannot be read as expected changes nothing and fails
the run, so GitHub sends an email about it.

Usage: update_models.py [--catalog FILE] [--page FILE] [--today YYYY-MM-DD]
"""
import argparse
import datetime
import json
import re
import sys
import urllib.request

PAGE = "https://platform.claude.com/docs/en/models/overview.md"
# installed copies refuse a service whose list names a family they do not know
FAMILIES = {"haiku": "cheap", "sonnet": "mid", "opus": "frontier", "fable": "frontier"}
REQUIRED = {"haiku", "sonnet", "opus"}
DEFAULTS = {"claude_cli": "newest:sonnet", "anthropic": "newest:haiku"}
MODEL_ID = re.compile(r"claude-([a-z]+)-(\d{1,2})(?:-(\d{1,2}))?")
# GitHub stops scheduled jobs after 60 days without a commit
RECHECK_DAYS = 30


def parse_id(model_id):
    m = MODEL_ID.fullmatch(model_id)
    if not m:
        raise ValueError(f"unexpected model id {model_id!r}")
    return m[1], (int(m[2]), int(m[3] or 0))


def current_models(page):
    """{family: id} from the first 'Claude API ID' table row of the page."""
    row = next((x for x in page.splitlines() if re.match(r"\|\s*Claude API ID\s*\|", x)), None)
    if row is None:
        raise ValueError("no 'Claude API ID' row on the page")
    found = {}
    for cell in row.strip().strip("|").split("|")[1:]:
        model_id = cell.strip().strip("`")
        family, version = parse_id(model_id)
        if family not in FAMILIES:
            print(f"::warning::{model_id}: family unknown to installed copies, left out")
        elif family not in found or version > parse_id(found[family])[1]:
            found[family] = model_id
    if REQUIRED - set(found):
        raise ValueError(f"families missing on the page: {sorted(REQUIRED - set(found))}")
    return found


def label(model_id):
    family, (major, minor) = parse_id(model_id)
    return f"Claude {family.capitalize()} {major}" + (f".{minor}" if minor else "")


def update(doc, found):
    """Move the families forward in place; returns what changed."""
    changes = []
    for provider, default in DEFAULTS.items():
        part = doc["providers"][provider]
        newest = part.setdefault("newest", {})
        fixed = [m for m in part.get("models", []) if not m["id"].startswith("newest:")]
        for family, model_id in found.items():
            old = newest.get(family)
            if old and parse_id(model_id)[1] < parse_id(old)[1]:
                print(f"::warning::{provider}: the page lists {model_id}, older than {old}; kept {old}")
            elif model_id != old:
                newest[family] = model_id
                changes.append(f"{provider}: {family} {old} -> {model_id}")
        listed = {m["id"] for m in fixed}
        new = [{"id": i, "label": label(i), "tier": FAMILIES[f]}
               for f, i in newest.items() if i not in listed]
        changes += [f"{provider}: listed {m['id']}" for m in new]
        part["models"] = [{"id": f"newest:{f}", "label": f"Claude {f.capitalize()}, always the newest", "tier": t}
                          for f, t in FAMILIES.items() if f in newest] + new + fixed
        part["default"] = default
    return changes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalog", default="catalog/models.json")
    ap.add_argument("--page")
    ap.add_argument("--today", default=datetime.datetime.now(datetime.timezone.utc).date().isoformat())
    a = ap.parse_args()
    if a.page:
        with open(a.page, encoding="utf-8") as f:
            page = f.read()
    else:
        req = urllib.request.Request(PAGE, headers={"User-Agent": "bibliosense-model-list"})
        with urllib.request.urlopen(req, timeout=30) as r:
            page = r.read().decode("utf-8")
    with open(a.catalog, encoding="utf-8") as f:
        doc = json.load(f)
    changes = update(doc, current_models(page))
    age = (datetime.date.fromisoformat(a.today) - datetime.date.fromisoformat(doc.get("checked", "2000-01-01"))).days
    if not changes and age < RECHECK_DAYS:
        print("No change.")
        return
    if changes:
        doc["updated"] = a.today
    doc["checked"] = a.today
    with open(a.catalog, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
    print("\n".join(changes) or "No new model; check date renewed.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        sys.exit(f"::error::Model list not updated: {exc}")
