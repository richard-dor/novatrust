# NovaTrust visual walkthrough

Open explorer.html locally. The evidence tab replays the public [test workbook](https://github.com/richard-dor/novatrust/blob/36a3379fa92af90968c48296807b1e7558100184/docs/capabilities/samples/workbook.md). The architecture tab follows the [target graph](../diagrams/architecture.dot). Select nodes to trace dependencies. No backend or network connection is needed to interact. Source links open GitHub.

## Maintaining this snapshot

The HTML is self-contained. Edit the rows, items, nodes and edges in its inline script together with the source revision and date. Keep the embedded README excerpt and GIF copies aligned with the landing page. The capability view records M01–M14 synthetic MVP acceptance separately from the 425 OCCF reviews and extended development. Verify all status changes against source records.

For optional regeneration, use Python with Pillow and set INTER_FONT_DIR to a folder containing Inter_400Regular.ttf and Inter_700Bold.ttf. Run `python animate.py` here to render both GIFs. Run `node verify.cjs` here for a simulated DOM smoke test. These are documentation tools only.

Check the two result distributions against the sample, preserve the unchanged findings and unknown result, and inspect both themes and narrow screens before merging. The root README contains the textual equivalent. In the explorer the motion toggle also hides animated README images. For reduced motion the text remains available.
