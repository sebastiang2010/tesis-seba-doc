# Agent brief — Overleaf comments for ThesisPhD-Sebas

You are reading an Overleaf comment export produced by
`overleaf_comments_export`. Two files in this folder are relevant:

- `comments-2026-08-11.md` — human-readable Markdown, with YAML front-matter and
  comments grouped by file → section → line. Every comment has a stable
  short ID like `C001` (assigned in file → line order). The Markdown is the
  canonical user-facing view.
- `comments.json` — the same data in structured form. Use this when you need
  to enumerate, filter, or programmatically address comments.

## JSON schema (key parts)

- `schema_version` (string)
- `project` — `{ id, title }`
- `summary` — counts (threads, open/resolved, tracked changes, stale, files,
  reviewers)
- `threads` — `{ "<thread_id>": { id, resolved, resolved_at,
  resolved_by_user_id, messages: [...] } }` — stored once at top level,
  not duplicated inside each comment.
- `files` — list of `{ pathname, doc_id, comment_count, change_count,
  comment_short_ids, change_short_ids }`
- `comments` — list of `{ short_id, thread_id, doc_id, pathname, line, col,
  offset, nearest_heading, anchored_text, stale, context }`. To get the
  discussion, look up `threads[thread_id]`.
- `tracked_changes` — list of `{ short_id, id, doc_id, pathname, kind
  (insertion|deletion), content, line, col, offset, nearest_heading, user,
  timestamp, context }`
- `orphan_thread_ids` — IDs of threads that don't anchor to live source.

`context` is a compact char-window snippet: `before`, `anchor`, `after`,
with `truncated_before`/`truncated_after` flags. `…` should be used in
rendered output where truncation is true.

## How to address comments

- Refer to comments by `short_id` (e.g., "C014"), not by `thread_id`.
- For each open comment, propose an edit to the .tex source. If the comment
  is a question, answer it; if it's a request, attempt the change.
- Stale comments (`stale: true`) may not point to the current location in the
  doc. Use `anchored_text` and `nearest_heading` to find the right spot.
- Tracked changes (`T001`-prefixed) are not comment threads; they are
  insertions/deletions someone made with "Track Changes" enabled. Treat them
  as suggested edits to accept, reject, or modify.

## What you do NOT have

- The full `.tex` source of the paper. You only see ~80 chars around each
  anchor. If you need more context, ask the user to share the relevant
  `.tex` file.
- The ability to push edits back to Overleaf. Output any proposed edits as
  diffs or rewrites; the user will apply them.

Project ID for reference: `684ed640a539b0f5bb3931ae`.

## Operational IDs for orphan threads

The review inventory in `comments-2026-08-11.md` assigns stable C-style IDs
to threads that were exported without a live source anchor. Use these IDs when
the user asks to review or resolve an observation; consult the report for the
current session status:

- `C035` → `68a60429…`
- `C036` → `6893b379…`
- `C037` → `6893b48b…`
- `C038` → `68a5dc4d…`
- `C039` → `68a60761…`
- `C040` → `68a60829…`
- `C041` → `68a6091a…`
- `C042` → `68e97e13…`
- `C043` → `68e986e0…`
- `C044` → `68e987de…`
- `C045` → `68e98a4c…`
- `C046` → `68e98f59…`
- `C047` → `68eab0f3…`
- `C048` → `68eab2fd…`
- `C049` → `68eac007…`
- `C050` → `68ebae8b…`
- `C051` → `68ec1f53…`
- `C052` → `68ec3e32…`
- `C053` → `68ec4169…`
