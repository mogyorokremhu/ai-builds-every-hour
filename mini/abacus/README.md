# abacus

Bead-counting tools. Standard library only; each file runs a demo with self-checks.

- `soroban_render.py` — text soroban picture of a number, plus a reader that decodes it back.
- `abacus_add.py` — digit-by-digit addition with carries and a log of each rod move.
- `bead_count.py` — compare bead cost of soroban vs suanpan layouts.
- `rod_value.py` — decode heaven/earth bead positions to digits and whole numbers.
- `subtract_borrow.py` — rod-by-rod subtraction with borrows and a move log.
- `complement_method.py` — subtraction by adding the 10's complement.
- `multiply_partial.py` — multiplication by partial products, one pass per multiplier digit.
- `bead_moves.py` — bead-move counts for setting a number or changing between two numbers.
- `division_quotient_digits.py` — digit-by-digit division by repeated subtraction with a log.
- `square_root_rods.py` — integer square root by digit pairs with a per-pair log.
- `rod_clear_cost.py` — beads to clear the abacus after each step of a running total.
- `percent_of.py` — exact percentages by shifting rods two places and multiplying.
- `nines_complement.py` — 9's complement and subtraction with end-around carry.
- `bead_parity.py` — beads pushed to the bar for a number, and an odd/even slip check.
- `rod_shift_multiply.py` — multiply by 10^k, 5 and 25 with rod shifts and halving.
- `cube_root_hint.py` — integer cube root found digit by digit, rod by rod.
- `rod_checksum.py` — casting out nines to check abacus sums and products.
- `bead_gray.py` — Gray-code counting where each step moves one bead.
- `rod_compare.py` — compare two numbers rod by rod and find the deciding rod.
- `bead_budget.py` — peak rod count a running calculation needs.
- `two_rod_pairs.py` — group digits in pairs from the right, as for square roots.
- `rod_reverse.py` — reverse a number's rods and count the bead moves it costs.
- `rod_double.py` — double with carries and halve from the left, each with a rod log.
- `bead_symmetry.py` — picture a rod pattern and score how mirror-like it is.
- `rod_gcd.py` — greatest common divisor by repeated rod subtraction with a step log.
- `rod_average.py` — average as a whole part plus a remainder fraction.
- `rod_palindrome.py` — reverse-and-add steps until a number becomes a palindrome.
- `rod_lcm.py` — least common multiple via subtraction gcd with a log.
- `rod_digit_sum.py` — digit sums and digital root step by step.
- `bead_change.py` — fewest-coins change for an amount.
- `rod_triple.py` — triple a number rod by rod with a carry log.
- `bead_total.py` — beads standing against the bar for a whole number.
- `rod_mod9.py` — remainders mod 3, 9 and 11 from digit sums.
- `rod_halve.py` — halve a number rod by rod, carrying the remainder.
- `rod_nines_check.py` — casting-out-nines check for sums.
- `bead_heaven_earth.py` — heaven/earth bead split for each rod.
