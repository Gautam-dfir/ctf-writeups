# Roast of the Month (Web, 331 solves)  —  TUCTF{1d0r_want_C0ff33_anym0r3}

Target: https://roast-of-the-month.tuctf.com

IDOR chain:
1. /uploads advertises a "Board Reserve Roast" with a judging review link /review/7714.
2. /review/7714 (a "private" review) leaks the hidden recipe UUID:
   9f4d8a7c-3333-6666-aaaa-333333333333
3. /recipe/9f4d8a7c-3333-6666-aaaa-333333333333 -> "President Secret Reserve"
   Flag: TUCTF{1d0r_want_C0ff33_anym0r3}

Root cause: object references (reviews/recipes) are directly fetchable with no
authorization check; a "private" review exposes the UUID of a restricted recipe.
