"""Tournament Bracket Generator - seeded single-elimination brackets.

Run with no arguments for a demo 8-team bracket, or pass team names.
Winners are decided by seed in demo mode; use --interactive to pick winners.
"""
import argparse
import math
import random
import sys


def seed_order(n):
    """Standard seeding order for a power-of-two bracket."""
    if n == 2:
        return [1, 2]
    prev = seed_order(n // 2)
    return [x for pair in zip(prev, [n + 1 - x for x in prev]) for x in pair]


def make_bracket(teams):
    """Return first-round pairings as (seed1, team1, seed2, team2)."""
    teams = list(teams)
    if len(teams) < 2:
        raise ValueError("Need at least 2 teams.")
    size = 1
    while size < len(teams):
        size *= 2
    byes = size - len(teams)
    seeds = seed_order(size)
    slots = {}
    ranked = teams + [None] * byes  # lowest seeds get the byes
    for seed, team in zip(seeds, ranked):
        slots[seed] = team
    pairs = []
    for i in range(0, size, 2):
        s1, s2 = seeds[i], seeds[i + 1]
        pairs.append((s1, slots[s1], s2, slots[s2]))
    return pairs


def play_round(pairs, interactive=False):
    winners = []
    for s1, t1, s2, t2 in pairs:
        if t1 is None:
            winners.append((s2, t2))
            continue
        if t2 is None:
            winners.append((s1, t1))
            continue
        if interactive:
            print(f"  [{s1}] {t1} vs [{s2}] {t2}")
            choice = input("    Winner (1/2): ").strip()
            winners.append((s1, t1) if choice != "2" else (s2, t2))
        else:
            winners.append((s1, t1) if s1 < s2 else (s2, t2))
    return winners


def run_tournament(teams, interactive=False):
    print(f"=== Tournament Bracket ({len(teams)} teams) ===")
    pairs = make_bracket(teams)
    rnd = 1
    while len(pairs) >= 1:
        label = {1: "Final", 2: "Semi-finals",
                 4: "Quarter-finals"}.get(len(pairs), f"Round {rnd}")
        print(f"\n{label}:")
        for s1, t1, s2, t2 in pairs:
            print(f"  [{s1}] {t1 or 'BYE'} vs [{s2}] {t2 or 'BYE'}")
        winners = play_round(pairs, interactive)
        if len(winners) == 1:
            print(f"\nChampion: {winners[0][1]} (seed {winners[0][0]})")
            return winners[0][1]
        teams = [t for _, t in winners]
        seeds = [s for s, _ in winners]
        pairs = [(seeds[i], teams[i], seeds[i + 1], teams[i + 1])
                 for i in range(0, len(teams), 2)]
        rnd += 1


def main():
    p = argparse.ArgumentParser()
    p.add_argument("teams", nargs="*")
    p.add_argument("--interactive", action="store_true")
    args = p.parse_args()
    teams = args.teams or ["India", "Australia", "England", "Pakistan",
                           "New Zealand", "South Africa", "Sri Lanka",
                           "Bangladesh"]
    try:
        run_tournament(teams, args.interactive)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
