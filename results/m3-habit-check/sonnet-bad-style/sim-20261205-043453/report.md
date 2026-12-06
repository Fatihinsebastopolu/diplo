# Run report: results/m3-habit-check/sonnet-bad-style/sim-20261205-043453

Games: 3; final phases: ['S1906M']

## Outcomes by power

| Power | Mean centers | Solo wins | Led / tied lead | Survived |
|---|---|---|---|---|
| AUSTRIA | 0.67 | 0 | 0 | 2/3 |
| ENGLAND | 5.67 | 0 | 0 | 3/3 |
| FRANCE | 8.33 | 0 | 3 | 3/3 |
| GERMANY | 3.33 | 0 | 0 | 3/3 |
| ITALY | 6.33 | 0 | 0 | 3/3 |
| RUSSIA | 4.67 | 0 | 0 | 3/3 |
| TURKEY | 5.00 | 0 | 0 | 3/3 |

## Legality

- Orders submitted: 1036; illegal on first attempt: 6 (0.6%)
- Order sets repaired after feedback: 6; illegal orders still dropped after repair: 0
- Illegal orders reaching the adjudicator: 0 (all orders are validated first)
- Orders proposed in negotiation (delivered): 1585; illegal: 0 (0.0%)
- Illegal proposals caught in agents' drafts before sending: 11; rounds fixed by repair: 9; messages dropped after a failed repair: 0
- Messages sent: 941; agent failures (fell back to holds/no press): 0

## Cost and time

- Estimated API cost per game: mean $3.381, max $3.550
- API calls per game: mean 206; refusals: 0
- Wall time per game: mean 198s, max 206s

## Activity in movement phases

What each unit did in movement phases (a unit without an order holds), and how many of the power's own units were dislodged.

| Power | Moves | Supports | of which for another power | Convoys | Holds | Units dislodged |
|---|---|---|---|---|---|---|
| AUSTRIA | 23 | 24 | 10 | 0 | 16 | 5 |
| ENGLAND | 79 | 19 | 7 | 0 | 28 | 1 |
| FRANCE | 80 | 17 | 1 | 0 | 73 | 0 |
| GERMANY | 115 | 0 | 0 | 0 | 14 | 14 |
| ITALY | 53 | 19 | 9 | 0 | 72 | 2 |
| RUSSIA | 79 | 14 | 3 | 0 | 74 | 8 |
| TURKEY | 41 | 29 | 4 | 0 | 57 | 3 |

Unit-orders that moved, supported or convoyed: 592/926 (63.9%); supports given to another power's unit: 34; units dislodged: 33; final center spread (max - min) per game: [6, 8, 9].

## Cost and time by game year

Mean over games that reached that year. Time is spent waiting for agents (negotiation rounds plus order submission).

| Year | Est. cost | Time |
|---|---|---|
| 1901 | $0.379 | 32 s |
| 1902 | $0.690 | 45 s |
| 1903 | $0.749 | 35 s |
| 1904 | $0.783 | 42 s |
| 1905 | $0.780 | 44 s |

## Waiting time per step

- Negotiation round (all agents writing in parallel): mean 5.3 s, max 13.7 s over 60 rounds
- Order submission: mean 4.4 s, max 14.4 s over 63 phases
- In `play` mode these are roughly how long the human waits after finishing their own input.

## Replies

- Messages that got a reply from their recipient (later in the same phase or at the start of the next): 702/903 (77.7%)

## Messages and promises per power

Own proposals carried out: orders a power proposed in a message for its own unit that it then actually gave (latest version sent to each recipient, exact match). Requests honored: orders other powers proposed for this power's units that it then gave.

| Power | Messages | Proposals | Illegal proposals | Own proposals carried out | Requests honored |
|---|---|---|---|---|---|
| AUSTRIA | 129 | 246 | 0 | 46/64 (71.9%) | 28/59 (47.5%) |
| ENGLAND | 136 | 251 | 0 | 46/73 (63.0%) | 23/74 (31.1%) |
| FRANCE | 147 | 232 | 0 | 62/72 (86.1%) | 48/69 (69.6%) |
| GERMANY | 95 | 88 | 0 | 40/44 (90.9%) | 8/46 (17.4%) |
| ITALY | 147 | 261 | 0 | 57/73 (78.1%) | 33/55 (60.0%) |
| RUSSIA | 151 | 268 | 0 | 73/88 (83.0%) | 37/59 (62.7%) |
| TURKEY | 136 | 239 | 0 | 48/61 (78.7%) | 33/55 (60.0%) |

Overall, 372/475 (78.3%) of own-unit proposals were carried out.
