# AI workflow

## Independent baseline

Stage 1 asks for an independent interpretation, supporting quotations, likely customer expectations and draft replies. The [v1 prompt](../ai/stage_1/v1/prompt.md) gives business definitions and the output format. It withholds original labels, Python rules and predictions.

1. Run `python main.py prepare`. Compare every ID and text in the [input snapshot](../ai/stage_1/v1/input.json) with [the original complaints](../data/complaints.csv) and check that the snapshot matches the [working input](../ai/stage_1/current_input.json). Inspect the prompt and free text for sensitive details. If found, stop, correct the fictional source and regenerate before sharing.
2. In a fresh conversation without project context, send only the exact prompt and input together. Record the tool, visible model settings, date and attempt ID.
3. Save the entire reply as UTF-8 `response.txt` alongside the prompt and snapshot. Preserve even malformed output, including fences or prose. Never overwrite an attempt. Use a new directory such as `v1_retry_1` for an identical retry and a new version for any instruction change.

Python controls which fields it exports. A model can still omit IDs, misquote text or infer an unsupported outcome. Automated checks precede human review against the originals. Keep all replies unsent.

On 2026-12-28 the participant inspected both files and used a fresh ChatGPT conversation with GPT-6.3 Astra and Medium reasoning for the independent baseline (`v1`). The participant saved the [complete response](../ai/stage_1/v1/response.txt) unchanged. No retries were reported. The findings await automated comparison and contextual review.
