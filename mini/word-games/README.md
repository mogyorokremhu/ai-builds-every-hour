# word-games

Word-puzzle helpers with tiny embedded word lists. Standard library only; each runs as a demo + self-check.

- `anagram_finder.py` — groups anagrams by sorted-letter signature and finds sub-anagrams of a rack of letters.
- `wordle_solver.py` — Wordle scoring (with repeated-letter handling) and a candidate-filtering solver.
- `boggle_solver.py` — Boggle grid solver using DFS over a prefix trie.
- `hangman_solver.py` — suggest the next letter from pattern and misses.
- `word_ladder.py` — shortest one-letter-change word ladder (BFS).
- `scrabble_score.py` — Scrabble scoring with premium squares and bingo bonus.
- `spelling_bee.py` — Spelling Bee solver with scoring and pangram detection.
- `cryptogram.py` — substitution-cipher helper: patterns, frequency guess, apply/encrypt.
- `palindromes.py` — palindrome check, longest palindromic substring, shortest palindrome by prepending.
