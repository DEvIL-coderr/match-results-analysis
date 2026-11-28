"""Run only Section 1: Cricket Match Results analysis."""
from src.match_analysis import run_match_analysis
from src.section_runner import run_section


if __name__ == "__main__":
    raise SystemExit(run_section(
        "SECTION 1 - MATCH RESULTS DATASET",
        "match",
        "match_",
        run_match_analysis,
    ))
