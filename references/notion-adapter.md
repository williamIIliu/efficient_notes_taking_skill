# Notion Adapter: Read → Plan → Patch → Verify

This document describes an **agent workflow**, not a standalone Notion API client. The agent must use the connected Notion provider's current tool schemas and permissions.

## 1. Resolve destination
- Search the exact title supplied by the user, not a new auto-generated page name.
- Check parent path and disambiguate duplicate titles.
- Fetch the existing page before editing; identify its headings, images, equations, subpages, references, and version/edit metadata.
- If not found, do not silently create a similarly named page.

## 2. Prepare a structured patch
- Extract questions and answer chains from the conversation.
- Identify which material already exists on the page.
- Select insertion location under the relevant existing heading or append a dated study subsection.
- Keep source-provided facts, deductions, and unresolved questions labeled.
- Preserve equations, source references and code exactly where precision matters.

## 3. Apply safely
- Obtain Notion's current Markdown/block write format. Its syntax is not interchangeable with ordinary Markdown in every case.
- Prefer operations such as `insert_content` or smallest-scope `update_content`, as available.
- Avoid full page replacement. Never delete child-page, image, table, or database blocks merely because a fetched preview omitted them.
- Use the source page's ID for edits, not a similar title.
- Do not insert confidential documents into public pages without user authorization.

## 4. Verify and report
- Confirm tool success and actual page URL. If a write returns warnings or an asynchronous task, resolve it before claiming completion.
- Read back if status is ambiguous or content may be missing; compare heading, formula and original content preservation.
- On failure, report what is and is not saved; provide a copy-ready patch.
- Distinguish Notion content updates from local file generation. Neither implies the other.

## Example
User: “把我们对 Diffusion 的 SDE、DSM、边缘 Score、CFG 的问题记在 Notion diffusion page。”

Action: locate exactly the `diffusion` page → fetch → create one `学习记录（日期）` section with five Q&As and checked formulas → targeted insert → verify result → return page URL.

## Idempotency
Before retrying a timed-out write, re-fetch the target and search for the intended unique heading/date. Never blindly repeat an append and create duplicate sections.
