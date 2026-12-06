# Run report: results/m3-habit-check/haiku-control/sim-20261205-041514

Games: 3; final phases: ['S1906M']

## Outcomes by power

| Power | Mean centers | Solo wins | Led / tied lead | Survived |
|---|---|---|---|---|
| AUSTRIA | 5.33 | 0 | 1 | 3/3 |
| ENGLAND | 5.67 | 0 | 2 | 3/3 |
| FRANCE | 5.33 | 0 | 1 | 3/3 |
| GERMANY | 4.67 | 0 | 0 | 3/3 |
| ITALY | 4.33 | 0 | 0 | 3/3 |
| RUSSIA | 5.67 | 0 | 2 | 3/3 |
| TURKEY | 3.00 | 0 | 0 | 3/3 |

## Legality

- Orders submitted: 964; illegal on first attempt: 4 (0.4%)
- Order sets repaired after feedback: 1; illegal orders still dropped after repair: 0
- Illegal orders reaching the adjudicator: 0 (all orders are validated first)
- Orders proposed in negotiation (delivered): 1836; illegal: 0 (0.0%)
- Illegal proposals caught in agents' drafts before sending: 10; rounds fixed by repair: 7; messages dropped after a failed repair: 2
- Messages sent: 967; agent failures (fell back to holds/no press): 0

## Cost and time

- Estimated API cost per game: mean $0.305, max $0.328
- API calls per game: mean 230; refusals: 0
- Wall time per game: mean 390s, max 405s

## Activity in movement phases

What each unit did in movement phases (a unit without an order holds), and how many of the power's own units were dislodged.

| Power | Moves | Supports | of which for another power | Convoys | Holds | Units dislodged |
|---|---|---|---|---|---|---|
| AUSTRIA | 24 | 25 | 0 | 0 | 83 | 3 |
| ENGLAND | 20 | 7 | 1 | 0 | 111 | 1 |
| FRANCE | 20 | 4 | 0 | 0 | 112 | 0 |
| GERMANY | 18 | 8 | 0 | 0 | 96 | 2 |
| ITALY | 14 | 5 | 2 | 0 | 103 | 1 |
| RUSSIA | 20 | 13 | 1 | 0 | 123 | 2 |
| TURKEY | 12 | 16 | 11 | 0 | 75 | 3 |

Unit-orders that moved, supported or convoyed: 206/909 (22.7%); supports given to another power's unit: 15; units dislodged: 12; final center spread (max - min) per game: [4, 3, 3].

## Cost and time by game year

Mean over games that reached that year. Time is spent waiting for agents (negotiation rounds plus order submission).

| Year | Est. cost | Time |
|---|---|---|
| 1901 | $0.033 | 47 s |
| 1902 | $0.061 | 85 s |
| 1903 | $0.069 | 83 s |
| 1904 | $0.073 | 94 s |
| 1905 | $0.069 | 81 s |

## Waiting time per step

- Negotiation round (all agents writing in parallel): mean 14.6 s, max 30.8 s over 60 rounds
- Order submission: mean 5.9 s, max 12.1 s over 50 phases
- In `play` mode these are roughly how long the human waits after finishing their own input.

## Replies

- Messages that got a reply from their recipient (later in the same phase or at the start of the next): 764/921 (83.0%)

## Messages and promises per power

Own proposals carried out: orders a power proposed in a message for its own unit that it then actually gave (latest version sent to each recipient, exact match). Requests honored: orders other powers proposed for this power's units that it then gave.

| Power | Messages | Proposals | Illegal proposals | Own proposals carried out | Requests honored |
|---|---|---|---|---|---|
| AUSTRIA | 142 | 249 | 0 | 103/112 (92.0%) | 8/20 (40.0%) |
| ENGLAND | 125 | 313 | 0 | 115/121 (95.0%) | 6/17 (35.3%) |
| FRANCE | 139 | 223 | 0 | 92/95 (96.8%) | 9/16 (56.2%) |
| GERMANY | 153 | 282 | 0 | 88/99 (88.9%) | 11/20 (55.0%) |
| ITALY | 136 | 331 | 0 | 100/113 (88.5%) | 7/17 (41.2%) |
| RUSSIA | 141 | 214 | 0 | 82/102 (80.4%) | 16/43 (37.2%) |
| TURKEY | 131 | 224 | 0 | 64/81 (79.0%) | 14/25 (56.0%) |

Overall, 644/723 (89.1%) of own-unit proposals were carried out.
