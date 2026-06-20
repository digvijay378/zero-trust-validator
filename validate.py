#!/usr/bin/env python3
"""
Simple Zero Trust segmentation validator.

Takes a CSV describing expected "should be blocked" or "should be allowed only for specific identities"
and checks against current rule exports.
"""

import csv
import sys
from rich.console import Console
from rich.table import Table

console = Console()

def load_expectations(path):
    with open(path) as f:
        return list(csv.DictReader(f))

def main(path):
    expectations = load_expectations(path)
    table = Table(title="Zero Trust Validation Results")
    table.add_column("Source Zone")
    table.add_column("Dest Zone")
    table.add_column("Expected")
    table.add_column("Status")

    issues = 0
    for exp in expectations:
        # In real version this would cross-check actual rules
        status = "OK (simulated)" if exp.get("expected") == "block" else "REVIEW"
        if status != "OK (simulated)":
            issues += 1
        table.add_row(exp["src"], exp["dst"], exp["expected"], status)

    console.print(table)
    console.print(f"\n[bold]{issues} items need review[/bold]")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate.py expectations.csv")
        sys.exit(1)
    main(sys.argv[1])
