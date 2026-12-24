#!/usr/bin/env python3
"""Run the latest Opus as a blind reviewer in a fresh, isolated Claude Code process.

The reviewer gets the review prompt and copies of the named files, nothing else:
no conversation, CLAUDE.md, memory, skills, MCP servers or earlier reports.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path.home() / "AI_research"
# Newest Opus. A full ID because the "opus" alias can lag behind a release (CLI 2.1.322 gave 5.5).
MODEL = "claude-opus-5-6"


def review_prompt_path():
    """The prompt version named in the root CLAUDE.md governs."""
    names = set(re.findall(r"review_prompt_v[\d_]+\.txt",
                           (ROOT / "CLAUDE.md").read_text(encoding="utf-8")))
    if len(names) != 1:
        sys.exit(f"Expected one review prompt named in {ROOT / 'CLAUDE.md'}, found {sorted(names)}")
    return ROOT / "GUIDELINES" / "ARTICLE_REVIEW" / names.pop()


def copy_into(packet, files, folder, neutral):
    """Copy files into packet/folder; return (packet name, source, sha256) rows."""
    (packet / folder).mkdir()
    rows = []
    for number, name in enumerate(files, 1):
        source = Path(name).resolve()
        if not source.is_file():
            sys.exit(f"Not a file: {name}")
        target = packet / folder / (f"{folder}_{number}{source.suffix}" if neutral else source.name)
        if target.exists():
            sys.exit(f"Two files are both named {source.name}; drop --keep-names")
        shutil.copyfile(source, target)
        digest = hashlib.sha256(target.read_bytes()).hexdigest()
        rows.append((f"{folder}/{target.name}", source, digest))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("artifact", nargs="+", help="file(s) under review")
    ap.add_argument("--out", required=True, help="report path (must not exist)")
    ap.add_argument("--spec", nargs="+", default=[], help="task specification or acceptance criteria")
    ap.add_argument("--source", nargs="+", default=[], help="source material the artifact relies on")
    ap.add_argument("--use", help="intended use of the artifact, in one neutral sentence")
    ap.add_argument("--keep-names", action="store_true", help="keep original file names")
    ap.add_argument("--web", action="store_true", help="let the reviewer search and fetch the web")
    ap.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    ap.add_argument("--model", default=MODEL, help=f"reviewer model ID (default {MODEL})")
    ap.add_argument("--timeout", type=int, default=1800, help="seconds")
    ap.add_argument("--dry-run", action="store_true", help="show the packet and command, call no model")
    args = ap.parse_args()

    out = Path(args.out).resolve()
    if out.exists():
        sys.exit(f"Report already exists, choose a new name: {out}")
    claude = shutil.which("claude")
    if not claude:
        sys.exit("claude CLI not found on PATH")
    prompt_file = review_prompt_path()
    review_prompt = prompt_file.read_text(encoding="utf-8")

    with tempfile.TemporaryDirectory(prefix="blind_review_") as tmp:
        packet = Path(tmp)
        neutral = not args.keep_names
        rows = copy_into(packet, args.artifact, "artifact", neutral)
        if args.spec:
            rows += copy_into(packet, args.spec, "spec", neutral)
        if args.source:
            rows += copy_into(packet, args.source, "source", neutral)

        task = [review_prompt, "\n---\n", "This is a blind review. Review the files listed below, "
                "all in the current directory. You have no information about who or what produced "
                "them or about earlier reviews; do not guess. Read every artifact file in full. "
                "Reply with the report only."]
        if args.use:
            task.append(f"Intended use: {args.use}")
        task.append("Files:\n" + "\n".join(f"- {name}" for name, _, _ in rows))

        tools = "Read,Grep,Glob" + (",WebSearch,WebFetch" if args.web else "")
        command = [claude, "-p", "--model", args.model, "--effort", args.effort,
                   "--safe-mode", "--restricted", "--strict-mcp-config",
                   "--tools", tools, "--allowedTools", tools,
                   "--permission-prompts", "none", "--no-session-persistence",
                   "--output-format", "json"]
        if args.dry_run:
            print("\n".join(f"{name} <- {source}" for name, source, _ in rows))
            print(f"prompt: {prompt_file}")
            print(subprocess.list2cmdline(command))
            return

        env = dict(os.environ, CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")
        # The prompt goes through stdin: it is too long for a Windows command line.
        run = subprocess.run(command, input="\n\n".join(task), cwd=packet, env=env,
                             capture_output=True, text=True, encoding="utf-8",
                             timeout=args.timeout)

    try:
        result = json.loads(run.stdout)
    except json.JSONDecodeError:
        sys.exit(f"Reviewer failed (exit {run.returncode}):\n{run.stderr or run.stdout}")
    if run.returncode or result.get("is_error") or not result.get("result"):
        sys.exit(f"Reviewer failed (exit {run.returncode}): {result.get('result') or run.stderr}")
    models = sorted(result.get("modelUsage", {}))
    if not any(m.startswith(args.model) for m in models):
        sys.exit(f"{args.model} is not in the run's usage ({models}); report discarded")

    header = [
        "# Blind review",
        "",
        f"- Date: {datetime.date.today().isoformat()}",
        f"- Models used: {', '.join(models)} (effort {args.effort})",
        f"- Review prompt: {prompt_file.name}",
        f"- Isolation: fresh process, safe and restricted mode, tools {tools}",
        f"- Intended use given: {args.use or 'none'}",
        "- Files (packet name, source, SHA-256):",
        *[f"  - {name}: {source} `{digest}`" for name, source, digest in rows],
    ]
    denials = result.get("permission_denials")
    if denials:
        header.append(f"- Tool calls denied during the review: {len(denials)}")
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("x", encoding="utf-8") as handle:
        handle.write("\n".join(header) + "\n\n---\n\n" + result["result"].strip() + "\n")
    print(f"Report: {out}\nModels: {', '.join(models)}")


if __name__ == "__main__":
    main()
