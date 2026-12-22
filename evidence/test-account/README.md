# Test-account screenshots

[Test-account runs](../../sessions/runs.md) · [Evidence and calculations](../README.md)

These 17 screenshots document the offers, the first two bets, two limit losses and previous seeds on our test account. We covered the display name and avatar on 16 images. The [third seed reveal](pair-c-revealed.png) already omitted the name. Each row lists the hash of the supplied image and the hash of its original. We retain the unredacted images privately.

**Reading the times.** The capture log uses UTC. The receipts show the time of the bet without a time zone. On 16 December, the A1 and A2 receipts show 11:00 AM alongside 14:00 UTC in the log. C1 shows 3:53 PM alongside 18:53 UTC. In those examples the displayed clock runs three hours behind UTC. A later capture can also show a bet from an earlier day.

The offer screens record settings. An earlier roll can remain on screen while the settings change. Only a settled result shows what happened to a wager. We captured A1, A2 and C1 after betting and before rotating the seed pair. We captured G4 after rotation. Previous Seeds shows completed periods. These images alone cannot establish when the full hash first appeared.

We provide [selected ticket records](../../raw/test-bets.csv) and a [summary of all 11 runs](../../sessions/runs.md). Four results have screenshots below. The other settlements come from transcriptions or later history. Some screenshots include partial round IDs. The [test replay](../../sessions/runs.md) uses seven retired pairs from this account. The [player replay](../../VALIDATION.md#player-replay) uses a separate retired pair. Full round IDs remain private.

## Boundary losses

| File | Captured (UTC where timed) | What it shows | SHA-256 of this file | SHA-256 of the original |
|---|---|---|---|---|
| [over-5050-tie-roll.png](over-5050-tie-roll.png) | 16 Dec 2026 18:53 | History of run C1, nonce 3,248: Over 50.50 at 49.5000% and 2.0002×, roll 50.50, $0.10 stake, payout $0.00 | `b43d6200c70aadabab32be736849f3bf6e63aeacb215f1adbae8dc4a26c7eda5` | `cc8a02aedadfcd60556ee13bded62bd540c3035255f872d5a2451f08142f5e81` |
| [over-5050-tie-round.png](over-5050-tie-round.png) | 16 Dec 2026 18:53 | The same bet expanded with the round ID prefix, nonce 3,248, client seed and server seed hash prefix | `725aed28245506ebb5907f542ce3d0fd8729601bf43eb0f3cc2fc399e7302c89` | `c20ee4241deae9d334a24030b63303147100e2393d121ccf7661934294addb7b` |
| [pair-c-revealed.png](pair-c-revealed.png) | 16 Dec 2026 18:55 | Previous Seeds after rotation: pairs A, B and C with last nonces 2, 4,506 and 3,248, pair C revealed | `899ac049f8c3b56c841b972116b71fa2e326f311eaa36f409fc36dd5a36c9404` | `899ac049f8c3b56c841b972116b71fa2e326f311eaa36f409fc36dd5a36c9404` |
| [between-2000-6950-roll.jpg](between-2000-6950-roll.jpg) | 18 Dec 2026 | History of run G4: Between 20.00–69.50 at 49.5000%, roll 20.00, $0.10 stake, payout $0.00 | `41ca05f4c804a8a3326fd4dd400a7ec81b016394f36f5445e9a7dec23d367946` | `599c2daeb82a7a2c998b62b934f1320ee3957a2c332c927fddea5872605ea78e` |
| [between-2000-6950-round.jpg](between-2000-6950-round.jpg) | 18 Dec 2026 | The same bet expanded: round ID prefix, nonce 2,390, client seed and server seed hash prefix | `ee2942c3fe064e1f4eeccf00a5aa1d82e4cb913f55af728f6b5337a6a648529b` | `c88404971b65632c9f41e3cd2c2724544fa9274725a0829b4369b6345ae18c7d` |

The G4 receipt shows 18 December, the day we reopened the 17 December bet. The receipt multiplier is 2.0000×. We recorded 2.0002× on the betting screen. The [receipt analysis](../receipts/README.md) explains why we distinguish the original terms from a later display.

The original Double Between log lacked the 80.00 result. In a later review, we matched the history record for D1, nonce 4,558, to the reconstructed roll. It shows a 10¢ stake and $0 paid. Both Double Between endpoint losses appear in our [six-result comparison](../receipts/README.md#six-0-boundary-results). The full receipts remain private.

## First two bets and the first seed reveal

| File | Captured (UTC where timed) | What it shows | SHA-256 of this file | SHA-256 of the original |
|---|---|---|---|---|
| [first-under-5000-roll.jpg](first-under-5000-roll.jpg) | 16 Dec 2026 14:00 | Run A1: Under 50.00 at 1.9802×, roll 59.84, no win | `67310491e142ce5c2d1f9df166919b4ed29376e14aa3cdd00ace89a870b16e75` | `2742c1b301cb0f7973ecee759dd4fa88c58355a021111176acf4917662e8000b` |
| [first-under-5000-history.jpg](first-under-5000-history.jpg) | 16 Dec 2026 14:00 | Run A1 in the history window | `d5a1e43828a14155508ac0a36b27ce575fe058423f6b0d39975f67eba2f668b6` | `336a523a1ed4af1a3451949e52695c8c939f5e37784d6458d7ba7471a3cd968d` |
| [first-over-9999-roll.jpg](first-over-9999-roll.jpg) | 16 Dec 2026 14:00 | Run A2: Over 99.99 at 9,900.9901×, roll 83.33, no win | `83f16eaa513d470aa11ce463aabc400dcb67845a3bee35625ec3d1370ef4ef0e` | `2a8948bc9646423f87907e2c29680e1c9bae081679b6235126c57557cd247b3f` |
| [first-over-9999-history.jpg](first-over-9999-history.jpg) | 16 Dec 2026 14:00 | Run A2 in the history window | `fa9c532e94977c2410d73ec6d15415e0dcf4471baa69129d2f14fcd0908f3626` | `95b81b1d19351121899c6ef63c6cfdb2493dfbd35fb2b2b0dbe2770ba8faf64e` |
| [first-over-9999-round.jpg](first-over-9999-round.jpg) | 16 Dec 2026 14:00 | Run A2 expanded: nonce 2, client seed and server seed hash prefix | `9b50c9fb1a5aa270cfc0754279269928eae7c646fdf3ce1b066697050171dc3e` | `04500ff3278bf3c6c8c00d8b9d2ad52bd374b6900baa38c289cfaa8a42115158` |
| [pair-a-revealed.jpg](pair-a-revealed.jpg) | 16 Dec 2026 14:04 | Previous Seeds after the first rotation: pair A, last nonce 2, revealed | `439b8b1de262ac61a65f007bcd419dcde75df88b5fecda6831d3375d3049d8bc` | `e3237c6dc5eee99568f39db96d3eb9e1ee05a9de2de43e655e030a85b4e598a3` |

## Offers before any range bet

These are previews. Later, we placed three narrow bets at the settings shown here. None landed on a limit.

| File | Captured (UTC where timed) | What it shows | SHA-256 of this file | SHA-256 of the original |
|---|---|---|---|---|
| [account-previous-tab-empty.jpg](account-previous-tab-empty.jpg) | 16 Dec 2026 13:11 | Previous Seeds on the new account, empty | `57ba7d9201b458f0f3cbd9a4e5de235e0d3a8ef8630f7e97ad7ce8c8c30f037c` | `c59adcc830c1ce6d975883b50639f54fd8ae67a07730093e91ebf15a30c7008c` |
| [form-over-9999.jpg](form-over-9999.jpg) | 16 Dec 2026 13:11 | Over 99.99 logged in: 0.0100%, 9,900.9901×, $400,000 maximum win | `7b16baf3b6e83c662446fee3755c04d7ba1b0a1796a8434af3fafd9fb4b66551` | `d6d31de011b4d227463f86df01527c0df1aa0fe4fd911f1c26995cc4a59fa8bf` |
| [form-under-0001.jpg](form-under-0001.jpg) | 16 Dec 2026 | Under 0.01 | `549386afaeb80e187ed3efb68410af44fbd5e7980c3a43860328889bbed4f2ce` | `cd972253962bf2252349e353b7d1e031837f0967db7dfcd65f6c2a433a4b71df` |
| [form-outside-0001-9999.jpg](form-outside-0001-9999.jpg) | 16 Dec 2026 | Outside 0.01–99.99 at 0.0200% and 4,950.4950× | `95ff79e435e7c14a7400237ce76dccd175dff17dcce80c1f56ff7e05e9544ade` | `49732e0eb80d976b6bc1ed51799542e50521eae8be874b96f79704cd3c7165c6` |
| [form-between-4999-5001.jpg](form-between-4999-5001.jpg) | 16 Dec 2026 | Between 49.99–50.01 | `12f047b99c70982adc9619b9edaab8de94e6296aa2f3b159149814ec599f1649` | `dc6c9390e7fc5dd151fa523c56a7f2412695e7393816a66cb3c1c06332b4702c` |
| [form-doublebetween-2000-2002-6000-6002.jpg](form-doublebetween-2000-2002-6000-6002.jpg) | 16 Dec 2026 | Double Between 20.00–20.02 and 60.00–60.02 at 0.0400% and 2,475.2475× | `86c87428cab05e6e10b65da2d71bb7408f2a5fca7f225acd3275e6f4099090ca` | `7acbb15b95d5dbb97513637bd5679d67ae151667eca80151078418fab5dc5a73` |
