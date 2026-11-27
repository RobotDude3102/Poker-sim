"""A small Texas Hold'em showdown simulator."""

from __future__ import annotations

import argparse
import random
from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from typing import Sequence


SUITS = "CDHS"
RANK_NAMES = {
    **{rank: str(rank) for rank in range(2, 11)},
    11: "J",
    12: "Q",
    13: "K",
    14: "A",
}
HAND_NAMES = (
    "high card",
    "one pair",
    "two pair",
    "three of a kind",
    "straight",
    "flush",
    "full house",
    "four of a kind",
    "straight flush",
)


@dataclass(frozen=True)
class Card:
    rank: int
    suit: str

    def __str__(self) -> str:
        return f"{RANK_NAMES[self.rank]}{self.suit}"


def _straight_high(ranks: Sequence[int]) -> int | None:
    unique_ranks = set(ranks)
    if 14 in unique_ranks:
        unique_ranks.add(1)
    ordered = sorted(unique_ranks, reverse=True)
    for start in range(len(ordered) - 4):
        run = ordered[start : start + 5]
        if run[0] - run[4] == 4:
            return run[0]
    return None


def _rank_five(cards: Sequence[Card]) -> tuple[int, ...]:
    ranks = [card.rank for card in cards]
    counts = Counter(ranks)
    groups = sorted(((count, rank) for rank, count in counts.items()), reverse=True)
    flush = len({card.suit for card in cards}) == 1
    straight_high = _straight_high(ranks)

    if flush and straight_high is not None:
        return (8, straight_high)
    if groups[0][0] == 4:
        quad = groups[0][1]
        kicker = max(rank for rank in ranks if rank != quad)
        return (7, quad, kicker)
    if groups[0][0] == 3 and groups[1][0] == 2:
        return (6, groups[0][1], groups[1][1])
    if flush:
        return (5, *sorted(ranks, reverse=True))
    if straight_high is not None:
        return (4, straight_high)
    if groups[0][0] == 3:
        trips = groups[0][1]
        kickers = sorted((rank for rank in ranks if rank != trips), reverse=True)
        return (3, trips, *kickers)
    pairs = sorted((rank for rank, count in counts.items() if count == 2), reverse=True)
    if len(pairs) == 2:
        kicker = next(rank for rank in ranks if rank not in pairs)
        return (2, *pairs, kicker)
    if len(pairs) == 1:
        pair = pairs[0]
        kickers = sorted((rank for rank in ranks if rank != pair), reverse=True)
        return (1, pair, *kickers)
    return (0, *sorted(ranks, reverse=True))


def evaluate_hand(cards: Sequence[Card]) -> tuple[int, ...]:
    """Return a comparable hand-strength tuple for five to seven cards."""
    if not 5 <= len(cards) <= 7:
        raise ValueError("A hand must contain between 5 and 7 cards.")
    if len(set(cards)) != len(cards):
        raise ValueError("A hand cannot contain duplicate cards.")
    return max(_rank_five(five) for five in combinations(cards, 5))


def simulate_hand(player_count: int, rng: random.Random | None = None) -> None:
    rng = rng or random.Random()
    deck = [Card(rank, suit) for suit in SUITS for rank in range(2, 15)]
    rng.shuffle(deck)

    player_hands = [deck[index * 2 : index * 2 + 2] for index in range(player_count)]
    board = deck[player_count * 2 : player_count * 2 + 5]
    results = [evaluate_hand(hole_cards + board) for hole_cards in player_hands]
    winning_rank = max(results)

    print(f"Board: {' '.join(map(str, board))}")
    for index, (hole_cards, result) in enumerate(zip(player_hands, results), start=1):
        print(
            f"Player {index}: {' '.join(map(str, hole_cards))} "
            f"- {HAND_NAMES[result[0]]}"
        )
    winners = [str(index + 1) for index, result in enumerate(results) if result == winning_rank]
    print(f"Winner{'s' if len(winners) > 1 else ''}: Player {', Player '.join(winners)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulate a Texas Hold'em showdown.")
    parser.add_argument(
        "-p",
        "--players",
        type=int,
        default=4,
        help="number of players (2-10; default: 4)",
    )
    args = parser.parse_args()
    if not 2 <= args.players <= 10:
        parser.error("--players must be between 2 and 10")
    simulate_hand(args.players)


if __name__ == "__main__":
    main()
