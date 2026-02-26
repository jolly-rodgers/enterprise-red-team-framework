#!/usr/bin/env python3

"""
AD Path Prioritizer
-------------------
Demonstrates how red team tooling can be extended to prioritize
Active Directory attack paths based on privilege concentration
and Tier 0 exposure.

This script is intended for defensive simulation and analysis only.
"""

import json
import sys
from typing import List, Dict


TIER_ZERO_GROUPS = [
    "Domain Admins",
    "Enterprise Admins",
    "Administrators"
]


def load_paths(file_path: str) -> List[Dict]:
    with open(file_path, "r") as f:
        return json.load(f)


def score_path(path: Dict) -> int:
    score = 0

    # Shorter paths = higher priority
    score += max(0, 10 - len(path.get("nodes", [])))

    # Tier 0 exposure = high impact
    for node in path.get("nodes", []):
        if node.get("name") in TIER_ZERO_GROUPS:
            score += 20

    # Service accounts increase risk
    for node in path.get("nodes", []):
        if "svc" in node.get("name", "").lower():
            score += 5

    return score


def analyze_paths(paths: List[Dict]) -> None:
    scored = []

    for path in paths:
        score = score_path(path)
        scored.append((score, path))

    scored.sort(reverse=True, key=lambda x: x[0])

    print("\n=== Prioritized Attack Paths ===\n")

    for score, path in scored:
        nodes = " -> ".join([node["name"] for node in path.get("nodes", [])])
        print(f"[Risk Score: {score}] {nodes}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python ad_path_prioritizer.py <paths.json>")
        sys.exit(1)

    file_path = sys.argv[1]
    paths = load_paths(file_path)
    analyze_paths(paths)


if __name__ == "__main__":
    main()
