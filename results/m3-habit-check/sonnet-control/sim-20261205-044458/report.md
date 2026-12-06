# Run report: results/m3-habit-check/sonnet-control/sim-20261205-044458

Games: 3; final phases: ['S1906M']

## Outcomes by power

| Power | Mean centers | Solo wins | Led / tied lead | Survived |
|---|---|---|---|---|
| AUSTRIA | 3.00 | 0 | 0 | 3/3 |
| ENGLAND | 4.00 | 0 | 0 | 3/3 |
| FRANCE | 5.67 | 0 | 2 | 3/3 |
| GERMANY | 5.67 | 0 | 2 | 3/3 |
| ITALY | 4.67 | 0 | 0 | 3/3 |
| RUSSIA | 6.00 | 0 | 2 | 3/3 |
| TURKEY | 5.00 | 0 | 1 | 3/3 |

## Legality

- Orders submitted: 1040; illegal on first attempt: 6 (0.6%)
- Order sets repaired after feedback: 6; illegal orders still dropped after repair: 0
- Illegal orders reaching the adjudicator: 0 (all orders are validated first)
- Orders proposed in negotiation (delivered): 1608; illegal: 0 (0.0%)
- Illegal proposals caught in agents' drafts before sending: 13; rounds fixed by repair: 12; messages dropped after a failed repair: 0
- Messages sent: 968; agent failures (fell back to holds/no press): 0

## Cost and time

- Estimated API cost per game: mean $4.020, max $4.160
- API calls per game: mean 249; refusals: 0
- Wall time per game: mean 209s, max 219s

## Activity in movement phases

What each unit did in movement phases (a unit without an order holds), and how many of the power's own units were dislodged.

| Power | Moves | Supports | of which for another power | Convoys | Holds | Units dislodged |
|---|---|---|---|---|---|---|
| AUSTRIA | 42 | 29 | 1 | 0 | 28 | 11 |
| ENGLAND | 67 | 19 | 11 | 0 | 34 | 5 |
| FRANCE | 54 | 13 | 2 | 0 | 84 | 10 |
| GERMANY | 37 | 18 | 6 | 0 | 85 | 10 |
| ITALY | 44 | 20 | 12 | 0 | 60 | 4 |
| RUSSIA | 64 | 26 | 3 | 0 | 70 | 8 |
| TURKEY | 55 | 22 | 4 | 0 | 50 | 4 |

Unit-orders that moved, supported or convoyed: 510/921 (55.4%); supports given to another power's unit: 39; units dislodged: 52; final center spread (max - min) per game: [5, 4, 3].

## Cost and time by game year

Mean over games that reached that year. Time is spent waiting for agents (negotiation rounds plus order submission).

| Year | Est. cost | Time |
|---|---|---|
| 1901 | $0.462 | 37 s |
| 1902 | $0.718 | 42 s |
| 1903 | $0.912 | 45 s |
| 1904 | $0.953 | 43 s |
| 1905 | $0.976 | 42 s |

## Waiting time per step

- Negotiation round (all agents writing in parallel): mean 5.1 s, max 8.7 s over 60 rounds
- Order submission: mean 4.7 s, max 13.7 s over 68 phases
- In `play` mode these are roughly how long the human waits after finishing their own input.

## Replies

- Messages that got a reply from their recipient (later in the same phase or at the start of the next): 740/924 (80.1%)

## Messages and promises per power

Own proposals carried out: orders a power proposed in a message for its own unit that it then actually gave (latest version sent to each recipient, exact match). Requests honored: orders other powers proposed for this power's units that it then gave.

| Power | Messages | Proposals | Illegal proposals | Own proposals carried out | Requests honored |
|---|---|---|---|---|---|
| AUSTRIA | 142 | 260 | 0 | 58/79 (73.4%) | 27/63 (42.9%) |
| ENGLAND | 134 | 219 | 0 | 49/62 (79.0%) | 25/58 (43.1%) |
| FRANCE | 141 | 240 | 0 | 64/74 (86.5%) | 36/54 (66.7%) |
| GERMANY | 139 | 194 | 0 | 56/69 (81.2%) | 21/31 (67.7%) |
| ITALY | 141 | 212 | 0 | 52/63 (82.5%) | 37/76 (48.7%) |
| RUSSIA | 137 | 255 | 0 | 55/74 (74.3%) | 23/45 (51.1%) |
| TURKEY | 134 | 228 | 0 | 45/55 (81.8%) | 36/51 (70.6%) |

Overall, 379/476 (79.6%) of own-unit proposals were carried out.
