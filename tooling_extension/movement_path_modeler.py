#!/usr/bin/env python3

"""
Movement Path Modeler
---------------------
Models lateral movement feasibility across a segmented enterprise network.

This is a planning and validation tool:
- It does NOT perform exploitation.
- It does NOT attempt authentication.
- It does NOT run remote execution.

It is intended to help a red team (and defenders) reason about:
- segmentation assumptions,
- administrative boundary enforcement,
- and where detection should trigger.

Input: network_graph.json
Output: candidate paths + preconditions + controls-to-validate.
"""

import json
import sys
from collections import deque
from typing import Dict, List, Tuple, Set


def load_graph(path: str) -> Dict:
    with open(path, "r") as f:
        return json.load(f)


def bfs_paths(graph: Dict, start: str, goal: str, max_depth: int = 6) -> List[List[str]]:
    """
    Simple BFS to find candidate paths from start to goal.
    """
    edges = graph.get("edges", {})
    paths = []
    q = deque([(start, [start])])
    visited_paths: Set[Tuple[str, ...]] = set()

    while q:
        node, path = q.popleft()
        if len(path) > max_depth:
            continue

        if node == goal:
            paths.append(path)
            continue

        for nxt in edges.get(node, []):
            new_path = path + [nxt]
            t = tuple(new_path)
            if t in visited_paths:
                continue
            visited_paths.add(t)
            q.append((nxt, new_path))

    return paths


def preconditions_for_hop(src: str, dst: str, node_meta: Dict) -> List[str]:
    """
    Return a list of preconditions typically required to move from src -> dst.
    This is conceptual and meant to drive discussion and validation.
    """
    dst_type = node_meta.get(dst, {}).get("type", "host").lower()

    if dst_type in ("dc", "domain_controller", "tier0"):
        return [
            "Tier 0 credentials or approved privileged access workflow",
            "Segmentation allows management traffic (should be tightly restricted)",
            "PAM / jump host policy enforcement"
        ]

    if dst_type in ("server", "fileserver", "appserver"):
        return [
            "Valid credentials with remote management rights",
            "Remote management protocol exposure (SMB/WinRM/WMI/RDP)",
            "EDR visibility on source and destination"
        ]

    return [
        "Valid credentials",
        "Network reachability (east-west controls)",
        "Endpoint telemetry enabled"
    ]


def controls_to_validate(dst: str, node_meta: Dict) -> List[str]:
    """
    Controls expected in a regulated enterprise (bank-style).
    """
    dst_type = node_meta.get(dst, {}).get("type", "host").lower()

    base = [
        "EDR behavioral detection and alerting",
        "Centralized log ingestion to SIEM",
        "Segmentation policy enforcement",
        "Privileged access governance"
    ]

    if dst_type in ("dc", "domain_controller", "tier0"):
        base.extend([
            "Tiered admin boundary enforcement (Tier 0 isolation)",
            "PAM approvals + session recording (where applicable)",
            "Immediate SOC alerting on non-approved privileged access"
        ])

    if dst_type in ("jump", "jumpbox", "bastion"):
        base.extend([
            "MFA enforced for access to jump systems",
            "Session controls / command restrictions",
            "Monitoring for unusual tool execution"
        ])

    return base


def print_paths(paths: List[List[str]], node_meta: Dict) -> None:
    if not paths:
        print("No candidate paths found within max depth.\n")
        return

    print("\n=== Candidate Movement Paths (Planning Output) ===\n")
    for idx, p in enumerate(paths, start=1):
        print(f"Path {idx}: " + " -> ".join(p))

        # Per-hop preconditions
        print("  Preconditions:")
        for i in range(len(p) - 1):
            hop_src, hop_dst = p[i], p[i + 1]
            for pre in preconditions_for_hop(hop_src, hop_dst, node_meta):
                print(f"    - {hop_src} -> {hop_dst}: {pre}")

        # Controls to validate at destination
        dst = p[-1]
        print("  Controls to Validate at Destination:")
        for c in controls_to_validate(dst, node_meta):
            print(f"    - {c}")

        # Metrics (example targets for discussion)
        print("  Measurement Targets:")
        print("    - Time-to-Detect (TTD): < 5 minutes for Tier 0 boundary violations")
        print("    - Time-to-Contain (TTC): < 30 minutes for confirmed privileged misuse")
        print("    - Alert Fidelity: High confidence / low false positives for Tier 0 access attempts")

        # Evidence artifacts (audit-ready)
        print("  Evidence Artifacts (Expected):")
        print("    - SIEM correlation event IDs / rule names")
        print("    - EDR detection telemetry timestamps")
        print("    - Authentication logs (e.g., 4624/4672 as applicable)")
        print("    - PAM / jump host access logs (where applicable)")

        print("")


def main():
    if len(sys.argv) != 4:
        print("Usage: python3 movement_path_modeler.py <network_graph.json> <start_node> <goal_node>")
        sys.exit(1)

    graph_path, start, goal = sys.argv[1], sys.argv[2], sys.argv[3]
    graph = load_graph(graph_path)
    node_meta = graph.get("nodes", {})

    paths = bfs_paths(graph, start, goal, max_depth=6)
    print_paths(paths, node_meta)


if __name__ == "__main__":
    main()
