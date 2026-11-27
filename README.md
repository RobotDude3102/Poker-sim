# Poker-sim

A simple command-line Texas Hold'em showdown simulator written in Python. It
deals two hole cards to each player, reveals a five-card community board, ranks
each player's best five-card hand, and announces the winner (including ties).
The Python command-line version does not simulate betting. A standalone browser
UI is also available, with animated cards, bot personalities, and an optional
auto-deal loop.

## Run

Requires Python 3.10 or newer. Simulate a hand with four players:

```bash
python poker_sim.py
```

Choose between 2 and 10 players:

```bash
python poker_sim.py --players 6
```

Open `poker_sim.html` in a browser to use the animated UI. In VS Code, open the
project folder and click **Go Live** in the Live Server extension; `index.html`
will forward to the table. Select 2–10 players, deal individual bot hands, or
start auto-deal to loop through hands; set the auto-deal interval between 0.1 and
3 seconds with the slider, or check **Fast mode** for a 0.01-second interval.
The browser may take longer to calculate a hand. Each hand starts with 1,000 play
chips and 10/20 blinds. By default stacks reset each hand; check **Persist chips
between hands** to carry each bot's stack forward. Bots with no chips sit out, and
play pauses if fewer than two selected bots have chips. Bots play simplified
betting rounds with one opening bet per street and no raises:

- **The Gambler** bets more aggressively, bluffs more often, and calls with lower
  estimated equity.
- **The Conservationist** bets less and requires more equity to continue, with a
  stronger fold bias against large bets.
- **The Balanced** uses middle-of-the-road settings.

Each bot independently switches to one of the other personalities after a
randomly selected 10–100 hands played. Changes are noted in the action log and
take effect on the next hand. The left-side **Personality Log** groups each
personality stint by hand range and shows the bot's chip total at the start and
end. When stacks reset each hand, chip changes accumulate for each personality
so its results remain visible across hands.

The UI shows the action log, chip stacks, and estimated equity. Estimates use
Monte Carlo runouts against random opponents and share ties. They inform bot
decisions but do not use opponents' hidden cards.

Run the hand-ranking tests:

```bash
python -m unittest
```
