"""Verify that GoogleTest's XML accounts for every case it ran."""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def check_results(directory):
    report = ET.parse(directory / "test.xml").getroot()
    log = (directory / "test.log").read_text(errors="replace")
    executed = len(re.findall(r"(?m)^\[ RUN +\]", log))
    reported = sum(case.get("status") == "run" for case in report.iter("testcase"))
    if report.tag != "testsuites" or not executed or reported != executed:
        raise ValueError(f"incomplete GoogleTest report: ran {executed}, reported {reported}")
    if report.findall(".//failure") or report.findall(".//error"):
        raise ValueError("GoogleTest reported failures or errors")
    print(f"Verified GoogleTest XML for all {reported} executed cases.")


if __name__ == "__main__":
    check_results(Path(sys.argv[1]))
