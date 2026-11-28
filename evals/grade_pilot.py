"""Apply manual grading JSON to an existing pilot report; does not call a model."""
import argparse
import json
from pathlib import Path

from run_pilot import grade_report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, required=True)
    parser.add_argument('--grades', type=Path, required=True)
    args = parser.parse_args()
    try:
        report = grade_report(args.report, args.grades)
    except (OSError, ValueError) as error:
        parser.exit(2, f'{error}\n')
    print(json.dumps(report['summary'], indent=2))
