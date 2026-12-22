# How to verify this package

Run commands from the repository root. The default checks use local files only. No login, wagering, browser automation, external packages or private records are needed.

## Python only

```sh
python3 -I verify.py
```

Python 3.9 or later checks the manifest, file hashes, local links, data tables, saved results and historical indexes. It exits with an error on a mismatch. To read a short walkthrough of the maths, run `python3 -I evidence/check.py` and compare with [results.txt](evidence/results.txt).

## Player replay

Run `python3 -I source/independent/check_player.py` to run just the player replay. The default `python3 -I verify.py` includes this check. For an independent implementation, run `node source/verifier/check.mjs` with Node.js 18 or later.

Both implementations use the same [replay input](raw/player-replay.json). A nonce is the round counter.

1. Match the SHA-256 hash of the retired server seed to the recorded hash.
2. Apply the [Dice calculation](evidence/README.md#count-the-tickets) to the retired pair at every nonce from **1 through 98,479**. Exactly **15** results should be **99.99**.
3. Check each of the **eight selected nonces**. All eight should be among those 15.

The [private comparison](REPORT.md#04-all-92482-rolls-matched) matched the sequence against the supplied results list and all 92,482 recorded wagers. Only the player’s wager file links the selected eight to Over 99.99. It records six other 99.99 rolls on Under and one on Over 99.98. The replay cannot establish when Duelbits committed to the seed or whether it accepted a wager. Confirming the selection, stake, price, settlement and wallet credits requires separate records.

The retired pair lets anyone reconstruct the entire sequence. Duelbits may be able to link it to the player’s account. The original results list, individual wagers, full round IDs and account recording remain private.

## Test-account replay

Run `python3 -I source/independent/check_runs.py` for the [test-account checks](sessions/runs.md) alone. These checks also run within `verify.py`.

1. Match the seven [retired test seeds](raw/test-pairs.csv) to their recorded hashes. Replay 17,294 rolls across the [11 runs](raw/test-runs.csv). The [21 selected tickets](raw/test-bets.csv) include ten rolls with no settlement entered. A blank does not mean a loss.
2. Compare the [replayed runs](analysis/test-runs.csv) with the nine recorded balance readings and the [counts used in the rounding analysis](evidence/rounding/account-runs.csv). Each of the six rolls on a limit corresponds to a zero payout in our later history sample. Five were also recorded in the original material.
3. Inspect [the alternative results](analysis/test-fits.csv). In the five runs with a limit hit, only treating every such hit as a loss reproduces each net when all other returns are fixed. The other six runs cannot distinguish how ties settle. Offsetting errors can produce the same total.
4. Compare the [17 screenshots](evidence/test-account/README.md) to the inputs. The integrity check compares each published image to its indexed hash. Checking the original files would require the private originals. Seed replay verifies the rolls. It cannot authenticate the selections, credits or the time each full hash first appeared.

## Receipt comparison

Run `python3 -I evidence/receipts/check.py` to check the [grouped receipts](evidence/receipts/README.md) separately. It also runs within `verify.py`. It compares the saved display rule with 701 sampled chances and 677 available layouts, checks the six test losses and models which player groups would change side. It cannot verify the original private inputs or establish which version the player saw.

For the wide Double Between setting, the [range table](analysis/ranges.csv) marks only four of sixteen scenarios as consistent with both observed losses. All sixteen remain possible for the separate narrow setting. Each row models an endpoint rule. Counting rows gives no estimate of how likely a rule is.

## Fractions of a cent

Run `python3 -I evidence/rounding/check.py` for the [payout checks](evidence/rounding/README.md) alone. These also run within `verify.py`. The separate JavaScript checker covers the odds and compensation calculations.

1. **Check the observed wins.** In the [701-result sample](evidence/receipts/test-sample.csv), use the count column and include only positive payouts. Of 331 wins, 101 give different answers when rounded down and rounded to the nearest cent. Compare each recorded gross payout with both calculations. A gross payout includes the stake.
2. **Compare the quotes.** The [45 transcribed previews](evidence/rounding/calculator-previews.csv) record profit after deducting the stake. Multiply the stake in cents by the full formula price, round down to whole cents, then subtract the stake. Using the four-decimal multiplier on screen can change the answer. For Under 90.01 the full multiplier is just below 1.1000×.
3. **Read the projections separately.** Of the [57 projections](evidence/rounding/rounding.csv), 45 correspond to recorded profit previews. The 12 formula-only projections cover Under 40.00 and Under 80.00 at 10¢, 25¢, 50¢, $1 and $10, plus Under 50.00 and Under 91.00 at $10. The expected losses assume the selected stake and setting are accepted, the same rolls win under each payout method and no residual credit follows. The sample contains no winning receipt for any of the 45 calculator combinations.
4. **Check the account arithmetic.** The [balance comparison](sessions/README.md#checking-the-balance) uses the original 701 results and 232 additional private observations. Use the [test-account replay](#test-account-replay) to check the 8,634 modelled wins behind the three payout calculations. Authenticating the original account activity, the terms on unsampled bets or any later credits requires more records.

## Independent calculation and rebuild

```sh
node source/verifier/check.mjs
```

The JavaScript implementation uses integer arithmetic and counts lengths and weights of disjoint intervals. The Python implementation enumerates individual ticket weights and constructs sets for the range tests. Both check the [player replay](#player-replay), four public example rolls, 19,600 target rows, 52 range cases, the proposed gross payment for eight bets and both [conditional minimums](analysis/conditional.csv). Each checks the two aggregate gross amounts against the arithmetic of the proposed remedy. The grouped player inputs cannot authenticate individual wagers or resolve how ties settled at those two targets. The two implementations share the published inputs and assumptions.

With Node.js 18 or later, npm and Python installed, the following reproduces the release. The setup command checks the runtimes. There is no install step.

```sh
npm run setup
npm run build
npm test
```

Test first if you want to catch local changes before regenerating. `npm run build` overwrites only the nine generated files in [analysis](analysis/README.md) and [normalized](normalized/README.md). It preserves the saved results, manifest, checksums and inputs. `npm test` runs both implementations and the integrity check without rebuilding. To check only file contents on macOS, use `shasum -a 256 -c SHA256SUMS.txt`. On Linux use `sha256sum -c SHA256SUMS.txt`.

## Source files

[The index](evidence/source-index.json) records the original URLs, lengths, hashes and exact zero-based byte offsets of the pricing, input and roll calculations. The [historical indexes](evidence/history/README.md) include an additional comparison client and public posts. The [2022 range check](evidence/history/range-gaps-2022.md) records the result of downloading both 2022 game files a second time. The historical checker compares overlapping metadata and verifies the saved announcement excerpt and comparison image against the source records. A successful default run does not imply that an external archive served the original bytes again.

To verify downloaded public files yourself, save the unmodified, decompressed bodies from the recorded URLs outside this repository. Keep the `id_` replay form for archives. Avoid reformatting or executing website code. Supply any number of those files by path.

```sh
python3 -I source/independent/check_history.py /path/to/launch-page.bin /path/to/client.bin
```

The checker identifies supplied bodies by SHA-256 and checks lengths and literal fragments at recorded offsets. It also recognises the two December 2026 source files and the dated post records. A missing file, changed URL response or error page cannot establish what was in the original file. The archive section explains the [historical comparison](evidence/history/README.md#reading-the-launch-file).

## What to verify manually

1. Compare the game screens with [offers.csv](raw/offers.csv). Its last column distinguishes each capture from the calculated examples. Check the exact multiplier field as well as the rounded headline.
2. Compare the [rules](evidence/rules.jpg) and [help page](evidence/help.jpg) with the [published verifier](evidence/verifier.jpg). Count the rolls greater than the target. The verifier produces a roll. The operator decides whether to credit it.
3. Read the [range assumptions](analysis/README.md#range-scenarios) alongside the [test record](sessions/README.md). Only specific boundaries were observed. Other settled results could change the inference.
4. Recompute the [proposed gross returns](analysis/payments.csv) using [stake groups](raw/stakes.csv). Each payment drops fractional cents before grouping. For the [two lower targets](analysis/conditional.csv), check the gross amounts with the optional ledger comparison. Apply the missing ticket probability once to each aggregate and round to cents.
5. Review the [claims](claims/claims.md) for the distinction between testimony, private verification and public arithmetic. An authorised holder can optionally [compare a local ledger](source/independent/LEDGER.md). The public release contains no player export.

## Integrity and scope

[manifest.json](manifest.json) lists the payload files and capture dates where recorded. [SHA256SUMS.txt](SHA256SUMS.txt) also covers the manifest and omits only itself. Use a trusted copy of that list or the release commit to compare downloads. Checksums detect changes against that reference. They do not authenticate the person who supplied an input or prove the date of collection.

If a check fails, preserve your copy and report the filename, command, version and error. Keep account identifiers, files and seeds out of a public issue.
