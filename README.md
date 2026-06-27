# Tic-Tac-Toe — Minimax AI

**An unbeatable Tic-Tac-Toe AI implemented with the Minimax algorithm — the AI plays optimally and can never be beaten, only drawn.**

## The Problem

Build an AI that plays Tic-Tac-Toe perfectly — not by hardcoding board patterns, but by reasoning about all possible future game states and choosing the move that maximizes its outcome against a rational opponent.

## What It Does

A pygame GUI lets you play against the AI. You pick X or O; the AI takes the other side. The AI uses Minimax to search the full game tree and return the action with the best guaranteed outcome — X maximizes utility (+1 win), O minimizes it (−1 win). On a 3×3 board the search is exhaustive (no pruning needed in practice).

## My Role

Solo — implemented all game logic (`player`, `actions`, `result`, `winner`, `terminal`, `utility`) and the full Minimax recursive search from scratch.

## Tech Stack

`Python` · `pygame` · `copy.deepcopy` (for immutable board states)

## The Hard Part

Correctly handling the terminal-state check before recursing. A common bug: calling `minimax` on a terminal board, which then iterates over an empty action set and returns `±inf` instead of the true utility. The fix: always call `terminal(board)` first and return `utility(board)` immediately if true.

The mutual recursion — `max_value` calls `min_value` and vice versa — mirrors the alternating nature of the game: X maximizes, O minimizes, back and forth until a terminal state.

## How to Run

```bash
pip install -r requirements.txt
python runner.py
```

## What I Learned

Minimax is clean when the game tree is small, but the state explosion is real — even a 3×3 board has 255,168 possible games. The key insight: `result()` must return a deep copy, not a mutated board, or all branches of the search tree share the same board object.

---

*CS50 AI with Python — Week 0: Search*
