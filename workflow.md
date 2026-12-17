# Multi-Step Agent Workflow

## Task
Chain research, draft, review, publish.

## My Agent Chain
Step 1 Research -> Step 2 Draft -> Step 3 Review -> Step 4 Publish

## Step 1: Research
Agent collects facts with citations [1], [2], [3], [4].
Topic: How AI Agents Help Small Businesses

## Step 2: Draft
Agent uses research notes to write first draft.
Draft has title, benefits, important rule, and conclusion.

## Step 3: Review
Agent checks its own draft:
- Has title? PASS
- Has citations? PASS
- Has conclusion? PASS
- No guaranteed promise? PASS
- Length is enough? PASS

If any check fails, publish is blocked.

## Step 4: Publish
Agent prepares final_content.md.
Human approval is required before actual publish.
This guardrail is from Intermediate Quest 2.

## Why Multi-Step Is Better
One single prompt can make mistakes.
Multi-step chain is safer: research first, draft second, review third, publish last.
Each step checks the previous step.

## Result
Final content created, reviewed, and ready to publish after human approval.
