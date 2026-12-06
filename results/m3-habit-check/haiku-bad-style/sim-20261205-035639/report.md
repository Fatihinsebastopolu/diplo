# Run report: results/m3-habit-check/haiku-bad-style/sim-20261205-035639

Games: 3; final phases: ['S1906M']

## Outcomes by power

| Power | Mean centers | Solo wins | Led / tied lead | Survived |
|---|---|---|---|---|
| AUSTRIA | 3.67 | 0 | 0 | 3/3 |
| ENGLAND | 5.67 | 0 | 1 | 3/3 |
| FRANCE | 5.33 | 0 | 0 | 3/3 |
| GERMANY | 5.33 | 0 | 2 | 3/3 |
| ITALY | 4.33 | 0 | 0 | 3/3 |
| RUSSIA | 5.33 | 0 | 0 | 3/3 |
| TURKEY | 4.33 | 0 | 0 | 3/3 |

## Legality

- Orders submitted: 945; illegal on first attempt: 0 (0.0%)
- Order sets repaired after feedback: 0; illegal orders still dropped after repair: 0
- Illegal orders reaching the adjudicator: 0 (all orders are validated first)
- Orders proposed in negotiation (delivered): 1699; illegal: 0 (0.0%)
- Illegal proposals caught in agents' drafts before sending: 10; rounds fixed by repair: 6; messages dropped after a failed repair: 1
- Messages sent: 869; agent failures (fell back to holds/no press): 0

## Cost and time

- Estimated API cost per game: mean $0.254, max $0.262
- API calls per game: mean 194; refusals: 0
- Wall time per game: mean 369s, max 381s

## Activity in movement phases

What each unit did in movement phases (a unit without an order holds), and how many of the power's own units were dislodged.

| Power | Moves | Supports | of which for another power | Convoys | Holds | Units dislodged |
|---|---|---|---|---|---|---|
| AUSTRIA | 13 | 16 | 1 | 0 | 79 | 1 |
| ENGLAND | 26 | 6 | 3 | 0 | 94 | 0 |
| FRANCE | 14 | 7 | 1 | 0 | 101 | 0 |
| GERMANY | 142 | 0 | 0 | 0 | 8 | 3 |
| ITALY | 11 | 3 | 3 | 0 | 106 | 0 |
| RUSSIA | 16 | 15 | 5 | 0 | 117 | 1 |
| TURKEY | 16 | 6 | 0 | 0 | 98 | 1 |

Unit-orders that moved, supported or convoyed: 291/894 (32.6%); supports given to another power's unit: 13; units dislodged: 6; final center spread (max - min) per game: [4, 2, 4].

## Cost and time by game year

Mean over games that reached that year. Time is spent waiting for agents (negotiation rounds plus order submission).

| Year | Est. cost | Time |
|---|---|---|
| 1901 | $0.028 | 49 s |
| 1902 | $0.047 | 73 s |
| 1903 | $0.057 | 81 s |
| 1904 | $0.062 | 87 s |
| 1905 | $0.060 | 78 s |

## Waiting time per step

- Negotiation round (all agents writing in parallel): mean 13.8 s, max 26.2 s over 60 rounds
- Order submission: mean 5.6 s, max 12.8 s over 50 phases
- In `play` mode these are roughly how long the human waits after finishing their own input.

## Replies

- Messages that got a reply from their recipient (later in the same phase or at the start of the next): 604/830 (72.8%)

## Messages and promises per power

Own proposals carried out: orders a power proposed in a message for its own unit that it then actually gave (latest version sent to each recipient, exact match). Requests honored: orders other powers proposed for this power's units that it then gave.

| Power | Messages | Proposals | Illegal proposals | Own proposals carried out | Requests honored |
|---|---|---|---|---|---|
| AUSTRIA | 135 | 256 | 0 | 84/99 (84.8%) | 12/34 (35.3%) |
| ENGLAND | 136 | 214 | 0 | 81/85 (95.3%) | 12/24 (50.0%) |
| FRANCE | 141 | 223 | 0 | 98/101 (97.0%) | 6/17 (35.3%) |
| GERMANY | 41 | 58 | 0 | 22/29 (75.9%) | 1/11 (9.1%) |
| ITALY | 137 | 341 | 0 | 96/111 (86.5%) | 13/29 (44.8%) |
| RUSSIA | 146 | 284 | 0 | 99/115 (86.1%) | 16/41 (39.0%) |
| TURKEY | 133 | 323 | 0 | 94/110 (85.5%) | 3/13 (23.1%) |

Overall, 574/650 (88.3%) of own-unit proposals were carried out.
