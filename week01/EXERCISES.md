# Week 1 — values, flow control, functions

Rules: blank file, no tutorials, no AI writing code. Stuck 15+ minutes → ask for a hint.
Run each one with `uv run week01\<file>.py`. Commit after each.

---

## 1. One-rep max — `one_rep_max.py` (main exercise)

1. Ask for a weight in kg and a number of reps.
2. Estimate the one-rep max with Epley: `weight × (1 + reps / 30)`.
3. Print the training weights at 60%, 70%, 80% and 90% of that max, rounded to the nearest 2.5 kg.
4. Bad input (not a number, a negative, zero reps) → explain and ask again. Never crash.
5. The calculation lives in its own function. So does the rounding.

**Check:** 100 kg × 5 reps → max ≈ 116.7 kg → 70, 82.5, 92.5, 105.

**Stretch:** if reps is 1, say "that already is your max" and skip the formula.

---

## 2. Reverse guessing game — `guesser.py`

You think of a whole number from 1 to 100. The *computer* guesses it.

1. Computer guesses; you answer `h` (too high), `l` (too low) or `c` (correct).
2. It must always find your number in **7 guesses or fewer**. Work out why 7.
3. When it wins, print how many guesses it took.
4. If your answers contradict each other (you cheated), it says so and stops.

**Check:** think of 1, then 100, then 37. Never more than 7 guesses.

---

## 3. Collatz explorer — `collatz.py`

Collatz rule: if n is even → n // 2, if odd → 3n + 1. Repeat until you reach 1.

1. `collatz_steps(n)` returns how many steps n takes to reach 1.
2. Find the number under 10,000 with the **most** steps, and print it with its step count.
3. Print the first 10 numbers whose step count is more than 100.

**Check:** `collatz_steps(27)` is 111. `collatz_steps(1)` is 0.

**Stretch:** make part 2 noticeably faster by remembering answers you've already worked out. Time it before and after with `time.perf_counter()`.

---

When all three are done, paste them in for a review.
