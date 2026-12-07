# Evaluation protocol

The regression suite uses 120 synthetic cases (8 phrase rules × 15 contexts), checking exact expected output, unchanged numerical/legal markers and idempotence. These cases are systematic variants, not 120 independent real-world narratives.

For contextual AI evaluation, use the synthetic examples in contextual.jsonl. Give the source and skill to an assistant, then compare its output against the required facts and qualifications. A human reviewer scores clarity, concision, naturalness and fidelity from 1–5. Reject any changed fact, omitted material qualification or invented claim regardless of style score. Record model, date, output and reviewer. Do not treat the CLI regression results as AI quality scores. Expand to independently authored narratives before claiming broad quality assurance.

No private audit records are included.
