import unittest

from poker_sim import Card, evaluate_hand


def cards(*codes: str) -> list[Card]:
    ranks = {"J": 11, "Q": 12, "K": 13, "A": 14}
    return [
        Card(ranks.get(code[:-1], int(code[:-1]) if code[:-1].isdigit() else 0), code[-1])
        for code in codes
    ]


class EvaluateHandTests(unittest.TestCase):
    def test_detects_ace_low_straight(self) -> None:
        hand = cards("AS", "2D", "3H", "4C", "5S", "KD", "QH")
        self.assertEqual(evaluate_hand(hand), (4, 5))

    def test_compares_kickers_to_break_pair_ties(self) -> None:
        stronger = cards("AS", "AD", "KH", "QC", "JS", "2D", "3H")
        weaker = cards("AH", "AC", "KD", "QC", "10S", "2H", "3D")
        self.assertGreater(evaluate_hand(stronger), evaluate_hand(weaker))

    def test_detects_royal_flush_as_top_straight_flush(self) -> None:
        hand = cards("AS", "KS", "QS", "JS", "10S", "2D", "3H")
        self.assertEqual(evaluate_hand(hand), (8, 14))

    def test_rejects_duplicate_cards(self) -> None:
        hand = cards("AS", "AS", "3H", "4C", "5S")
        with self.assertRaises(ValueError):
            evaluate_hand(hand)


if __name__ == "__main__":
    unittest.main()
