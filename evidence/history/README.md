# How far back does the Dice evidence go?

**17 February 2022 is the earliest date in this record for the combination of a 99.99 typed Over limit, the displayed pricing formula and a published verifier capped at 99.99.** Whether the server accepted that exact bet and how it settled a tie in 2022 remain open questions. We recommend reviewing standard Dice from launch.

## What players saw

[Read the preserved 315-byte announcement excerpt](2022-02-17-announcement.txt) · [Open the two offers from 19 February](2022-02-19-under-over.webp)

![The same 33.00 target shown at 33.0000% Under and 67.0000% Over](2022-02-19-under-over.webp)


On 17 February, [Duelbits announced Dice on X](https://x.com/Duelbits/status/1494423591055917057). The same day, the **duelbits** account that started the [BitcoinTalk thread](https://bitcointalk.org/index.php?topic=5279042.msg59284529#msg59284529) linked directly to Dice and advertised “only 1% house edge!”

On 19 February, a [forum member](https://bitcointalk.org/index.php?topic=5279042.msg59299522#msg59299522) posted a [side-by-side comparison](https://imgur.com/j8HBeI8). Under 33.00 showed 33.0000% and Over 33.00 showed 67.0000%. The latter counts 6,700 rolls. On a scale from 0.00 to 99.99, 6,699 rolls exceed 33.00. Counting 33.00 itself would bring the total to 6,700. The image records the offer only.

[Public post details](public-posts.json) distinguish post dates from retrieval dates. The image hashes cover the specific artwork and screenshot renditions. The forum page hash covers the HTML retrieved in December 2026. The separately recorded 315-byte excerpt contains the claim and game link. Live pages may change.

## What the archives establish

| Capture in UTC | Finding |
| --- | --- |
| [16 Feb 2022](https://web.archive.org/web/20220216115722id_/https://duelbits.com/static/js/main.6f515fe7.chunk.js) | A comparison file contains Dice Duels. Four standard Dice strings were absent from that file. This cannot establish when standard Dice first went live. |
| [17 Feb 2022 game page](https://web.archive.org/web/20220217214125id_/https://duelbits.com/dice) | At byte 7,115 the page names the [client file captured 52 seconds later](https://web.archive.org/web/20220217214217id_/https://duelbits.com/static/js/main.63eda138.chunk.js). |
| 17 Feb and [2 Dec 2022](https://web.archive.org/web/20221202050132id_/https://duelbits.com/static/js/main.f7b72c94.chunk.js) | Both clients show the typed Over maximum, pricing and verifier described below. The minimum separation in the Between and Double Between controls changed from 0.01 to 0.02 across these captures. Server acceptance of the narrowest ranges is unknown. |
| [3 Aug 2023](https://web.archive.org/web/20230803235127id_/https://duelbits.com/static/js/main.25223c06.chunk.js) and [12 Jan 2024](https://web.archive.org/web/20240112174132id_/https://duelbits.com/static/js/main.c9c889de.chunk.js) | Same Over pricing and published verifier range. We could not establish the typed maximum from these files. |
| 19 Nov 2024, 5 Mar, 20 Sep and 25 Dec 2025 | [Four Arquivo.pt captures](captures.json) retain the Over pricing and ticket display expressions. We draw no conclusion about the verifier range or maximum input from these captures. |

We [downloaded the February and December 2022 game files again](range-gaps-2022.md) from the same archive URLs. Both files matched the original hashes, lengths and recorded code positions. This corroborates the typed range limits in the two captured versions. We have no settlement record for either historical setting.

### Reading the launch file

1. **Input.** The Over settings at byte 1,489,395 cap typed values at 99.99. The field uses the mode’s typing limit at 1,495,804. The client converts 99.99 to 9,999 at 1,460,982.
2. **Price.** At 534,137 the client counts 10,000 minus the target in hundredths. That leaves one ticket, or 0.01%. The multiplier at 534,343 uses `100 / (1.01 × chance in percentage points)`, giving approximately 9,900.99×.
3. **Range.** The standard Dice verifier at 1,330,548 takes a remainder modulo 10,000 at 1,330,684. Its outputs run from 0 to 9,999. Dividing by 100 gives 0.00 to 99.99.
4. **Settlement.** At 1,461,616 the client reads the result, win flag and payout separately. A strict Over comparison would leave no winning roll at 99.99. The archived client cannot tell us whether the server paid ties. Dated settlement records or the corresponding server rules would resolve that question.

These are individual snapshots. They establish neither uninterrupted operation nor the number or value of affected bets.

## Check the record offline

From the repository root, run `python3 evidence/history/verify.py`. This checks the metadata against the [shared source index](../source-index.json) and verifies the saved excerpt and comparison image without downloading anything. The comparison file is unique to this folder. The shared index also contains later live references outside this historical review.

For a byte-level check, save one or more unmodified response bodies from the `url` fields in [captures.json](captures.json) or [public-posts.json](public-posts.json). Use the final archive replay URL including `id_`. Save the decompressed response without reformatting, transcoding or executing it. Then run `python3 evidence/history/verify.py page.bin client.bin` with the files you saved.

The checker matches each supplied body by SHA-256, checks its length and looks up the literal fragments at zero-based byte offsets. Archive entries also carry the Base32 SHA-1 payload digest. The checker can identify the forum excerpt separately. If a replay returns an error page, a different timestamp or rewritten content, check the response before interpreting a mismatch. The package includes the forum excerpt and the 19 February comparison. The complete forum HTML, launch artwork and complete client files remain external.
