# Tic-Tac-Toe AI using Search Algorithms

## Objective

To implement and compare different AI search algorithms for playing Tic-Tac-Toe.

## Algorithms Implemented

1. Minimax
2. Alpha-Beta Pruning
3. Heuristic Alpha-Beta Search
4. Monte Carlo Search

## Features

* Interactive Tic-Tac-Toe game.
* User can choose the AI algorithm.
* AI automatically selects the best move.
* Supports game state evaluation and decision making.

## Algorithm Descriptions

### Minimax

Explores the complete game tree and chooses the optimal move assuming perfect play from both players.

### Alpha-Beta Pruning

Optimized version of Minimax that eliminates branches that cannot affect the final decision.

### Heuristic Alpha-Beta Search

Uses Alpha-Beta pruning with a heuristic evaluation function and limited search depth.

### Monte Carlo Search

Uses random simulations to estimate the quality of possible moves and selects the most successful one.

## Test Cases

* Empty board
* Winning move available
* Blocking opponent's winning move
* Draw situations
* Terminal game states

## Conclusion

The program demonstrates different AI search techniques and their application in solving the Tic-Tac-Toe game. Each algorithm uses a different strategy for selecting the best move and making decisions.

