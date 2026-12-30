#!/usr/bin/env python3
"""Safe AI instruction preview builder.

Default mode is read-only. --write-preview writes Markdown previews only into
an explicitly supplied staging directory outside managed production paths.
It never updates GEMINI.md / CLAUDE.md / AGENTS.md, skills, or Claude packs.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SYS = ROOT / "LO_TRINH_PHAT_TRIEN" / "02_HE_THONG"
CHANNELS = {
    "KH": "LO_TRINH_PHAT_TRIEN/01_KENH/KH_KHOA_HOC_GIAI_MA",
    "LS": "LO_TRINH_PHAT_TRIEN/01_KENH/LS_BI_AN_BON_PHUONG",
    "SH": "LO_TRINH_PHAT_TRIEN/01_KENH/SH_SINH_HOC_QUANH_MINH",
    "LK": "LO_TRINH_PHAT_TRIEN/01_KENH/LK_LINH_KIEN_QUANH_TA",
    "TC": "LO_TRINH_PHAT_TRIEN/01_KENH/TC_TIEN_BAC_DE_HIEU",
    "TT": "LO_TRINH_PHAT_TRIEN/01_KENH/TT_THE_GIOI_THUAT_TOAN",
    "SA": "LO_TRINH_PHAT_TRIEN/01_KENH/SA_DOC_SACH_CUNG_MINH",
    "TN": "LO_TRINH_PHAT_TRIEN/01_KENH/TN_TIN_RO_MOI_NGAY",
    "QL": "LO_TRINH_PHAT_TRIEN/01_KENH/QL_QUAN_LY_DE_HIEU",
    "MB": "LO_TRINH_PHAT_TRIEN/01_KENH/MB_ME_BE_MAC_DEP",
}
REQUIRED_GLOBAL = [
    "rules/V12_MASTER_CONSTITUTION.md",
    "rules/V3_CONTENT_RETENTION_PLAYBOOK.md",
    "rules/OWNER_RULES.md",
]
REQUIRED_CHANNEL = ["GEMINI.md", "CONFIG/channel_profile.json"]


def contained(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def build_preview(code: str) -> tuple[str, list[str]]:
    if code not in CHANNELS:
        raise ValueError(f"unknown channel code: {code}")
    missing = []
    ch = ROOT / CHANNELS[code]
    sources = []
    for rel in REQUIRED_GLOBAL:
        p = SYS / rel
        if not p.is_file():
            missing.append(str(p.relative_to(ROOT)))
        else:
            sources.append((p, p.read_text(encoding="utf-8")))
    for rel in REQUIRED_CHANNEL:
        p = ch / rel
        if not p.is_file():
            missing.append(str(p.relative_to(ROOT)))
        else:
            sources.append((p, p.read_text(encoding="utf-8")))

    lines = [
        f"# AI INSTRUCTION PREVIEW — {code}",
        "",
        "> Preview only. This file is not a production instruction and is not auto-installed.",
        "",
        "## Precedence",
        "1. Owner safety and explicit owner decisions.",
        "2. Global constitution and legal/platform constraints.",
        "3. Channel profile and channel-specific identity.",
        "4. Format playbook.",
        "5. Episode brief.",
        "",
        "## Source inventory",
    ]
    for p, body in sources:
        lines.append(f"- `{p.relative_to(ROOT)}` — {len(body.splitlines())} lines")
    if missing:
        lines += ["", "## Missing required sources"] + [f"- {x}" for x in missing]
    lines += [
        "",
        "## Conflict handling",
        "- Do not resolve conflicting voice, visual-ratio, image-generation, or word-count rules silently.",
        "- Mark unresolved items DECISION_REQUIRED and preserve existing channel configuration.",
        "- Generated instructions are derived outputs, never canonical policy sources.",
        "- Never run sync_all.py or sync_ai_files.py as part of preview generation.",
        "",
        "## Required review",
        "- Confirm source precedence and each unresolved policy decision.",
        "- Check that channel identity is preserved.",
        "- Compare proposed instructions against current generated files for retired-rule leakage.",
    ]
    return "\n".join(lines) + "\n", missing


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--channel", choices=sorted(CHANNELS), default="KH")
    parser.add_argument("--write-preview", action="store_true", help="Write preview into --output-dir; otherwise read-only.")
    parser.add_argument("--output-dir", type=Path, help="Required staging directory when --write-preview is used.")
    args = parser.parse_args()

    preview, missing = build_preview(args.channel)
    print(f"[PREVIEW] channel={args.channel} missing_sources={len(missing)}")
    for item in missing:
        print(f"[MISSING] {item}")
    if args.write_preview:
        if args.output_dir is None:
            parser.error("--write-preview requires --output-dir")
        out = args.output_dir.resolve()
        managed = [
            ROOT / "LO_TRINH_PHAT_TRIEN/01_KENH", ROOT / ".agents/skills",
            SYS / "claude_projects_pack",
        ]
        if any(contained(out, p) or contained(p, out) for p in managed):
            parser.error("output directory overlaps a managed production path")
        out.mkdir(parents=True, exist_ok=True)
        target = out / f"{args.channel}_AI_INSTRUCTION_PREVIEW.md"
        target.write_text(preview, encoding="utf-8")
        print(f"[WRITTEN] {target}")
    else:
        print("[READ_ONLY] no files written")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
