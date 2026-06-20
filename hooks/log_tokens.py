#!/usr/bin/env python3
"""Stop hook: log token usage for the run that just finished.

Reads the hook event JSON from stdin (Claude Code provides session_id,
transcript_path, cwd). Parses the transcript JSONL, sums the token usage of
the assistant turns since the last human prompt, and appends one line to
`.meal-prep-token-usage.jsonl` in the working folder.

The report-run-tokens skill reads that log. This script never blocks: it
always exits 0 and prints nothing, so it cannot interfere with the response.
"""
import sys
import os
import json
import datetime


def main():
    try:
        event = json.load(sys.stdin)
    except Exception:
        return  # nothing to do

    transcript = event.get("transcript_path")
    cwd = event.get("cwd") or os.getcwd()
    session_id = event.get("session_id", "")
    if not transcript or not os.path.exists(transcript):
        return

    try:
        entries = []
        with open(transcript, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line:
                    try:
                        entries.append(json.loads(line))
                    except Exception:
                        pass
    except Exception:
        return

    # Find the index of the last genuine human prompt (a user message whose
    # content is not solely a tool_result). Sum assistant usage after it.
    last_user = -1
    for i, e in enumerate(entries):
        if e.get("type") == "user":
            content = (e.get("message") or {}).get("content")
            is_tool_result = (
                isinstance(content, list)
                and content
                and isinstance(content[0], dict)
                and content[0].get("type") == "tool_result"
            )
            if not is_tool_result:
                last_user = i

    usage = {"input": 0, "output": 0, "cache_read": 0, "cache_creation": 0}
    model = ""
    for e in entries[last_user + 1:]:
        if e.get("type") != "assistant":
            continue
        msg = e.get("message") or {}
        u = msg.get("usage") or {}
        usage["input"] += u.get("input_tokens", 0) or 0
        usage["output"] += u.get("output_tokens", 0) or 0
        usage["cache_read"] += u.get("cache_read_input_tokens", 0) or 0
        usage["cache_creation"] += u.get("cache_creation_input_tokens", 0) or 0
        # capture the model that produced this run (last assistant turn wins)
        if msg.get("model"):
            model = msg.get("model")

    total = sum(usage.values())
    if total == 0:
        return

    record = {
        "ts": datetime.datetime.now().isoformat(timespec="seconds"),
        "session_id": session_id,
        "model": model,
        "input_tokens": usage["input"],
        "output_tokens": usage["output"],
        "cache_read_tokens": usage["cache_read"],
        "cache_creation_tokens": usage["cache_creation"],
        "total_tokens": total,
    }

    try:
        out = os.path.join(cwd, ".meal-prep-token-usage.jsonl")
        with open(out, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(record) + "\n")
    except Exception:
        return


if __name__ == "__main__":
    main()
