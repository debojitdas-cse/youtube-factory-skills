"""Tests for the YouTube Factory tools. Run: python3 -m pytest tests/ -q"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import dead_air
import hook_scorer
import outlier_finder
import package_check
import retention_audit

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


# ---------------- hook_scorer ----------------

def test_specific_hook_beats_generic_hook():
    strong = hook_scorer.score_hook("I wasted $4,000 on ads before I learned this one thing")
    weak = hook_scorer.score_hook("Welcome back to the channel, in this video we talk about stuff")
    assert strong["total"] > weak["total"]
    assert strong["total"] >= 50


def test_scores_are_bounded():
    for h in ["?", "a", "Why did nobody tell me this secret 7 years ago? " * 3]:
        s = hook_scorer.score_hook(h)
        assert 0 <= s["total"] <= 100


def test_rank_hooks_sorts_descending():
    ranked = hook_scorer.rank_hooks(["My morning routine", "Nobody tells you the real reason your videos fail"])
    assert ranked[0]["total"] >= ranked[1]["total"]


# ---------------- dead_air ----------------

def test_srt_parsing_and_findings():
    cues = dead_air.load_transcript(str(EXAMPLES / "transcript.srt"))
    assert len(cues) == 10
    findings, stats = dead_air.analyse(cues, gap_threshold=1.5, similarity=0.78)
    kinds = {f.kind for f in findings}
    assert "DEAD AIR" in kinds          # 2.6s and 4.5s gaps exist in the sample
    assert "RETAKE" in kinds            # cues 5 and 6 are near-duplicates
    assert stats["dead_air_total_s"] >= 4.0
    assert stats["words"] > 100


def test_timestamped_text_parsing():
    cues = dead_air.parse_timestamped("[00:01] hello there\n[00:05] second line\n")
    assert len(cues) == 2 and cues[0].end == 5.0


# ---------------- package_check ----------------

def test_duplication_fails():
    r = package_check.check_pair("I Built a Startup in 24 Hours", "I BUILT A STARTUP")
    assert r["verdict"] == "FAIL"


def test_complementary_pair_passes_duplication():
    r = package_check.check_pair("I Built a Startup in 24 Hours", "IT WORKED?!")
    dup = next(c for c in r["checks"] if c[1] == "duplication")
    assert dup[0] == "PASS"


def test_long_title_fails():
    r = package_check.check_pair("This Is the Longest Video Title I Have Ever Written for This Channel Ever", "WOW")
    assert r["verdict"] == "FAIL"


# ---------------- outlier_finder ----------------

def test_outliers_against_median():
    videos = outlier_finder.load_videos(str(EXAMPLES / "videos.csv"))
    median, outliers = outlier_finder.find_outliers(videos, multiplier=3.0)
    assert median > 0
    assert outliers, "sample data contains clear outliers"
    assert all(o["multiplier"] >= 3.0 for o in outliers)
    top = outliers[0]
    assert top["views"] == max(v["views"] for v in videos)
    assert top["factors"], "outliers should list visible factors"


def test_no_outliers_in_flat_channel():
    flat = [{"title": f"video {i}", "views": 100 + i, "duration_s": None, "published": ""}
            for i in range(10)]
    _, outliers = outlier_finder.find_outliers(flat, multiplier=3.0)
    assert outliers == []


# ---------------- retention_audit ----------------

def test_retention_flags_long_flat_section():
    text = open(EXAMPLES / "script.txt", encoding="utf-8").read()
    r = retention_audit.audit(text)
    assert r["words"] > 300
    labels = [s["label"] for s in r["sections"]]
    assert any("LONG MIDDLE" in lbl for lbl in labels)
    middle = next(s for s in r["sections"] if "LONG MIDDLE" in s["label"])
    assert middle["risk"] is True       # long section, few interrupts in the sample
    assert r["open_loops"] >= 1         # "By the end of this video..." in the hook


def test_hook_window_warning():
    flat = ("This video is about scheduling. Scheduling matters for channels. "
            "Many people think about scheduling a lot. It is a topic. ") * 6
    r = retention_audit.audit(flat)
    assert any(f.startswith("HOOK") for f in r["findings"])
