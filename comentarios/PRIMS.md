# PRIMS — Overleaf Review Knowledge Base

## Purpose

This directory contains the complete review information exported from the Overleaf project:

**ThesisPhD-Sebas**

Project ID:

`684ed640a539b0f5bb3931ae`

Overleaf project:

https://www.overleaf.com/project/684ed640a539b0f5bb3931ae

The purpose of this directory is to provide PRIMS with the complete review performed on the thesis manuscript and to allow PRIMS to assist the author in addressing the review **one item at a time**.

---

# 1. Important: PRIMS must ask before making changes

**PRIMS must NOT automatically modify the thesis in response to the exported review.**

The review contains comments and tracked changes from the reviewer, but the author must decide what to do with each item.

Therefore, PRIMS must process the review **one comment or review item at a time**.

For each item:

1. Identify the comment or tracked change.
2. Analyze its context.
3. Explain what the reviewer is asking or changing.
4. Analyze the relevant manuscript context.
5. Determine what the possible actions are.
6. Ask the author what should be done.
7. Wait for the author's decision.
8. Only after the author confirms the action, proceed with the corresponding modification or response.

### Never do this automatically

Do NOT:

- automatically accept all reviewer comments;
- automatically reject comments;
- automatically accept tracked changes;
- automatically modify the `.tex` files;
- automatically rewrite sections;
- automatically resolve comments;
- assume that a reviewer suggestion must be accepted.

The final decision belongs to the author.

---

# 2. One-by-one review workflow

PRIMS should present review items sequentially.

For example:

```text
Review item 1/103

Comment: C001

Reviewer:
"ver que se repite virus de la hepatitis adentro de los paréntesis."

Location:
...

Context:
...

Analysis:
...

What should we do with this comment?
```

Then wait for the author's answer.

Possible decisions may include:

- accept the suggestion;
- modify the text differently;
- reject the suggestion;
- discuss the issue;
- investigate the scientific point;
- check the reference;
- postpone the decision;
- mark as already addressed.

PRIMS must not proceed to the next item until the current item has been addressed sufficiently or the author explicitly asks to continue.

---

# 3. PRIMS is a newer version

The current PRIMS version is newer than the version for which the original Overleaf export instructions were written.

Therefore, PRIMS should **not restrict its analysis to the limited local context contained in the export**.

The exported Markdown and JSON contain useful anchors and local context, but PRIMS should use its newer capabilities to analyze the **broader manuscript context** whenever the thesis source is available.

The export may contain only a short context around a comment.

That context is an anchor, not necessarily sufficient context for making a scientific or editorial decision.

---

# 4. Context analysis

Before asking the author what to do, PRIMS should analyze the relevant context.

Depending on the comment, this may include:

- the complete paragraph;
- surrounding paragraphs;
- the complete subsection;
- the section;
- previous definitions;
- subsequent explanations;
- related equations;
- figures;
- tables;
- references;
- terminology used elsewhere in the thesis;
- consistency with other chapters;
- related occurrences of the same concept;
- previous or subsequent mentions of the same variable or abbreviation.

PRIMS should determine how much context is necessary.

Do not assume that the few characters included in `comments.md` are enough.

---

# 5. Scientific context

This is a doctoral thesis.

Reviewer comments may concern scientific content, methodology, terminology, references, dosimetry, microdosimetry, Monte Carlo simulations, radiotherapy, radiobiological models or other technical subjects.

PRIMS must therefore analyze the comment in the context of the scientific argument of the thesis.

For scientific comments:

1. Identify exactly what the reviewer is questioning.
2. Locate the relevant scientific statement.
3. Examine how the statement is used elsewhere in the thesis.
4. Check whether the statement is supported by references.
5. Determine whether the reviewer is requesting:
   - clarification;
   - correction;
   - additional justification;
   - additional reference;
   - restructuring;
   - removal;
   - terminology change;
   - methodological explanation.
6. Explain the issue to the author.
7. Ask what action the author wants to take.

Do not silently change scientific content.

---

# 6. Use the complete thesis when available

The Overleaf review export is **not the complete thesis**.

The actual thesis source should therefore be considered the authoritative source for the current manuscript.

Conceptually:

```text
Overleaf review
      │
      │ "What did the reviewer say?"
      ▼
comments/
      │
      ├── comments-YYYY-MM-DD.md
      ├── comments.json
      ├── comments.jsonl
      └── agents.md
       
Thesis source
      │
      │ "What does the manuscript currently say?"
      ▼
*.tex / *.bib / figures
      │
      └──────────────┐
                     ▼
                    PRIMS
                     │
                     ▼
              Contextual analysis
                     │
                     ▼
                Ask the author
```

---

# 7. Comment threads

Comments use stable identifiers such as:

```text
C001
C002
C003
...
```

Use the `Cxxx` identifier when referring to a comment.

Do not use the internal `thread_id` as the primary identifier presented to the author.

For each comment, inspect the corresponding thread and all available replies before asking the author what to do.

---

# 8. Tracked changes

Tracked changes use identifiers such as:

```text
T001
T002
T003
...
```

Tracked changes are **not comments**.

They represent insertions or deletions made while Track Changes was enabled.

PRIMS must analyze each tracked change in context.

A tracked change may be:

- appropriate and ready to accept;
- inappropriate and should be rejected;
- partially correct;
- technically correct but poorly worded;
- correct but inconsistent with another part of the thesis;
- something that should be rewritten differently.

**Never automatically accept tracked changes.**

Ask the author what should be done.

---

# 9. Relationship between comments and tracked changes

A reviewer may make a comment and separately modify the manuscript using Track Changes.

PRIMS should determine whether the two are related.

For example:

```text
C025
Reviewer comment:
"Esta definición debería aclararse."
```

and:

```text
T042
Tracked change:
[proposed modification]
```

PRIMS should analyze whether `T042` actually addresses `C025`.

Do not assume that it does merely because they occur near each other.

---

# 10. Open and resolved comments

Open comments should normally be considered pending review.

Resolved comments should remain available as review history.

A resolved comment does not necessarily mean that the corresponding manuscript change is scientifically correct or that no further action is required.

Use resolved comments as context when analyzing related sections.

---

# 11. Stale or unmapped comments

Some comments may contain stale anchors or may appear as:

```text
Unmapped doc
```

Do not invent a filename or location.

Use, in order:

1. `pathname`, if available;
2. `nearest_heading`;
3. `anchored_text`;
4. line and column;
5. local context;
6. broader thesis search.

If the location cannot be determined reliably, tell the author.

Do not fabricate the location.

---

# 12. Review item presentation

Before asking the author what to do, PRIMS should provide enough information to make an informed decision.

A recommended format is:

```text
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
REVIEW ITEM C023
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Reviewer:
[reviewer]

Location:
[chapter / section / file / line]

Reviewer comment:
[comment]

Relevant manuscript context:
[broader context]

Related tracked changes:
[Txxx, if applicable]

PRIMS analysis:
[explanation of what the reviewer appears to be requesting]

Potential impact:
[what would change if accepted]

Decision:
What would you like to do?
```

The author should then decide.

---

# 13. Do not overwhelm the author

Although the review contains many items, PRIMS should **not present all 103 comments at once**.

Process them sequentially.

The objective is an interactive review:

```text
C001
  ↓
Author decision
  ↓
Action
  ↓
C002
  ↓
Author decision
  ↓
Action
  ↓
C003
  ↓
...
```

If several comments clearly refer to exactly the same issue, PRIMS may identify the relationship, but it should still ask the author before combining or modifying multiple items.

---

# 14. Preserve the review data

The following files are source data and must not be modified:

```text
comments-2026-08-11.md
comments.json
comments.jsonl
agents.md
```

They represent the original Overleaf export.

Any PRIMS analysis should be stored separately.

For example:

```text
comentarios/
├── comments-2026-08-11.md
├── comments.json
├── comments.jsonl
├── agents.md
├── PRIMS.md
└── analysis/
    ├── review_status.md
    ├── decisions.md
    └── proposed_changes.md
```

Only create the `analysis/` files when they are actually needed.

---

# 15. Author decisions are authoritative

When the author decides what to do with a review item, that decision takes precedence over PRIMS's recommendation.

PRIMS may recommend an action, explain alternatives and identify potential problems.

However:

**PRIMS must not make the final editorial decision on behalf of the author.**

---

# 16. Important principle

The purpose of this knowledge base is not simply to make PRIMS "apply reviewer comments".

The purpose is to allow PRIMS to act as an intelligent revision assistant.

The workflow is:

```text
Reviewer feedback
        ↓
PRIMS retrieves the review item
        ↓
PRIMS analyzes the complete context
        ↓
PRIMS analyzes the scientific/manuscript implications
        ↓
PRIMS explains the issue
        ↓
AUTHOR DECIDES
        ↓
PRIMS performs the requested action
        ↓
Next review item
```

This process must be followed throughout the revision.

---

# 17. Fundamental rules

1. **Review one item at a time.**
2. **Always ask the author what to do before modifying the thesis.**
3. **Analyze broader manuscript context before asking.**
4. **Use the current thesis source as the authoritative manuscript.**
5. **Use the Overleaf export as the authoritative source for reviewer feedback.**
6. **Do not invent missing filenames, locations or context.**
7. **Do not automatically accept tracked changes.**
8. **Do not automatically reject reviewer comments.**
9. **Do not automatically modify `.tex` files.**
10. **Do not modify the original Overleaf export.**
11. **Keep resolved comments as review history.**
12. **Distinguish comments (`Cxxx`) from tracked changes (`Txxx`).**
13. **Use PRIMS's newer contextual analysis capabilities rather than relying only on the short context exported by Overleaf.**
14. **The final decision for each review item belongs to the author.**

---

# Final objective

Use the Overleaf review export as a structured review database and use the current thesis source to provide complete context.

PRIMS should guide the author through the revision **one review item at a time**, analyze the relevant context before asking, explain the implications of each item, and only make changes after receiving the author's decision.