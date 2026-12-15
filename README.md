# Tiny LIS

[![Competition](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Joppy26/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Joppy26/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Golfed Python 3.13 solver for the [Tiny LIS bounty](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817): given T test cases of N signed 32-bit integers, it prints the length of the longest strictly increasing subsequence per case. `main.py` is **266 bytes**, stdlib only, no network.

## How it works

Patience sorting with `bisect_left`: for each number, replace the first tail value >= it, or append. The tail list length is the LIS length. O(N log N) per case.

## Run

The grader runs `python3 main.py` with the case mounted at `/input/<id>.in`; answers go to `/output/<id>.out`. To test locally, mount an input file at `/input` and an empty dir at `/output`, then run `python3 main.py`. Or grade with the kit: `node cli/makefun.mjs grade-local --kit <kit> --bot <this repo> --driver docker`.
