# Typed range limits in the 2022 game files

[Historical record](README.md) · [Worked examples](../README.md#earlier-typed-limits) · [Source index](../source-index.json)

The February 2022 browser controls allowed a gap of **0.01** per interval on Between and Double Between. By the December capture, both required **0.02**. The two captures do not date the change more precisely.

For example, 50.00–50.01 fits the February bounds. There is no roll strictly inside that interval. If the server accepted this bet and excluded both limits, no roll could win. We have no 2022 wager or settlement showing that happened.

## Checking the copies

The team downloaded another copy of each game file from the same archive links on 16 December 2026. Both matched the byte lengths and SHA-256 values in the [source index](../source-index.json). A repeat download checks that the archived code is reproducible. It supplies no additional evidence about server behaviour.

| Archive capture | Decoded bytes | SHA-256 |
|---|---:|---|
| [17 Feb 2022](https://web.archive.org/web/20220217214217id_/https://duelbits.com/static/js/main.63eda138.chunk.js) | 1,891,607 | `f95a7e139b42dbee71b45706a251c238ad2e55f712d816a63a67a8b38c0a8ca6` |
| [2 Dec 2022](https://web.archive.org/web/20221202050132id_/https://duelbits.com/static/js/main.f7b72c94.chunk.js) | 2,585,934 | `415496bddd11a404eec41199157cf9c1062b636b6cf44c0f407d5e57c667a1bc` |

## Where to look

Offsets start at zero in the decoded response. The first expression caps the left input and the second sets the minimum for the right input. The slider has separate bounds.

| Capture | Between | Double Between |
|---|---|---|
| 17 Feb | `firstMaxValue:x[1]-.01` at 1,492,731 and `secondMinValue:x[0]+.01` at 1,492,813 | 0.01 at 1,493,101 and 1,493,210 |
| 2 Dec | `firstMaxValue:R[1]-.02` at 1,852,641 and `secondMinValue:R[0]+.02` at 1,852,723 | 0.02 at 1,853,012 and 1,853,121 |

To [check the bytes](../../VALIDATION.md#source-files), save both unmodified, decompressed files outside the repository. From the repository root run the following with their local paths.

```sh
python3 -I source/independent/check_history.py /path/to/february.bin /path/to/december.bin
```

The check identified both game captures at `2022-02-17T21:42:17Z` and `2022-12-02T05:01:32Z` and matched the recorded fragments at their offsets. The package contains the indexes. The full archive bodies remain external.
