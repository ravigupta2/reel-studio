# Maintain the workflow

Use these practices when extending the skill, renderer or automation.

- **Clarify the decision.** Inspect the existing files first. Ask one consequential question at a time and propose a default. Example — does “silent” mean no audio stream or a muted track for a later mix?
- **Define shared terms.** A source is immutable input. A select is a chosen interval. A master is the approved export. A preview is a review copy. A cue is an event on the output timeline. Record hard-to-reverse choices with the reason and consequence.
- **Prototype the uncertainty.** Render one transition, one caption line or one sound cue before building an episode. Write an observable acceptance criterion. Split the work into small complete changes that can each be checked.
- **Reproduce a defect.** Remove private data. Build the shortest repeatable example that fails for the reported reason. Pin frame rate, seed, input and environment. Repeat it. Rank possible causes, predict the signal each would produce and change one variable at a time.
- **Test the fix.** Start with a failing check. Make the smallest correction, rerun the failure and verify a valid file still passes. Inspect the result through the normal entry point. Remove temporary diagnostics.
- **Keep interfaces small.** Separate picture decisions, sound cues and verification. Put renderer-specific complexity behind a clear input and output contract. Reuse a proven implementation before adding another dependency.
- **Review and hand off.** Inspect the actual change, note risks with reproduction steps, record checks and name the next action. Include approved copy, exact timing, file paths, unresolved issues and the latest verified output. Keep the handoff inside the project.
- **Improve the guide.** Turn repeated failures into a short instruction or test. Keep the entry point concise and move specialized recipes into linked files. Recheck example commands and links after edits.

For optional engineering skills, use `grill-me` for a brief, `grill-with-docs` for decisions that affect the project vocabulary, `domain-modeling` for shared definitions, `prototype` for uncertain motion, `diagnosing-bugs` for a reproducible failure, `tdd` for a regression, `code-review` for the final change, `handoff` for continuity and `writing-for-agents` for concise instructions. Use `research` for an external claim, `to-spec` and `to-tickets` for larger work, and `retro` for a recurring issue. Keep ticket creation and external publication subject to the user's authorization.

Example regression — run the generated demo with `--audio absent` and expect a failure. Run it with `--audio present` and expect a pass. A file that merely opens could fail the brief.
