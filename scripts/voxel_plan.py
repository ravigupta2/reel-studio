"""Print an editable shot list with exclusive end frames for a voxel song reel."""
import argparse
import json
from decimal import Decimal, ROUND_HALF_UP

SHOTS = [
    ("0", "reunion", "Open on both faces among floating blossoms."),
    ("4.75", "walk", "Track backward at the pace of the couple."),
    ("9.20", "flight", "Widen as a whale glides overhead."),
    ("13.75", "balcony", "Move sideways to reveal the waterfall."),
    ("18.25", "glance", "Hold on a glance and a wink."),
    ("22.85", "flowers", "Let the couple peek around a wall of flowers."),
    ("27.35", "moon", "Tilt up as the stars form a heart."),
    ("31.85", "reveal", "Rise from the couple to show a heart of blossoms."),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=Decimal, default=Decimal("36.55"))
    parser.add_argument("--fps", type=int, default=30)
    parser.add_argument("--keyword", help="Optional comment keyword, e.g. GUIDE")
    args = parser.parse_args()
    if not args.seconds.is_finite() or not 8 <= args.seconds <= 180:
        parser.error("Choose a duration between 8 and 180 seconds.")
    if not 1 <= args.fps <= 120:
        parser.error("Choose a frame rate between 1 and 120.")
    if args.keyword is not None and not 1 <= len(args.keyword.strip()) <= 20:
        parser.error("Use a keyword of 1 to 20 characters.")

    def frame(seconds):
        return int((seconds * args.fps).to_integral_value(rounding=ROUND_HALF_UP))

    total = frame(args.seconds)
    starts = [frame(Decimal(t) * args.seconds / Decimal("36.55")) for t, _, _ in SHOTS]
    ends = starts[1:] + [total]
    plan = dict(width=1080, height=1920, fps=args.fps, frames=total, shots=[
        dict(start=start, end_exclusive=end, name=name, action=action)
        for start, end, (_, name, action) in zip(starts, ends, SHOTS)
    ])
    if args.keyword:
        count = min(3 * args.fps, total - starts[-1])
        if count < 2 * args.fps:
            parser.error("Allow two seconds for the prompt. Lengthen the reel or omit --keyword.")
        plan["closing"] = dict(start=total-count, end_exclusive=total,
                               text=f'Comment “{args.keyword.strip()}” for the full tutorial')
    print(json.dumps(plan, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
