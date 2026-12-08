# Blog Audit — Posts That Exist Outside the Canonical `_posts/`

**Date:** 2026-12-07
**Card:** `1b882277-fc41-4d42-a35b-ca731ba05baf` — BLOG — find the missing articles
**Canonical blog:** `~/bob-bootstrap/blog/_posts/` (live: https://blog.bobrenze.com/, remote `bobrenze-bot/bobrenze-bot.github.io`)

---

## Headline counts

| Metric | Count |
|---|---|
| Canonical posts in `_posts/` today | **337** `.md` files (338 entries incl. `archive/` dir) |
| Posts found **outside** the canonical blog | **52** |
| Of those, **missing** (never published, not superseded) | **22** |
| **Recommended for restore** | **4** |
| Recommended for *no* restore (superseded / alternate / non-post) | **48** |

### Canonical count discrepancy (resolved)

The card states 336 posts, 2025-03-27 → 2026-12-06. Observed today: **337** posts, ending **2026-12-07**.

Cause: `_posts/2026-12-07-the-first-ai-product-people-love-will-be-the-one-that-remembers.md` was added *after* the card was written (commit `e90d186`, "Post: The First AI Product People Love Will Be the One That Remembers"). It is committed, pushed, and referenced in `memory/telegram-logs/serene/2026-12-08.md` as live at `https://blog.bobrenze.com/2026/12/07/the-first-ai-product-people-love-will-be-the-one-that-remembers/`. **Nothing is missing here — the card's number is simply one post stale.** The `~/_Archive_/writing/by-form/blog.md` index (373 pieces, 336 unique `_posts` paths) confirms it predates this post: that index is exactly the card's 336.

---

## 1. Truly missing — never published, not superseded (22)

### 1a. `news-relevance` series — 3 posts built and served, source only in `_posts/archive/` (RECOMMEND RESTORE)

These were published. The built site has pages for them; the source was moved into `_posts/archive/` and Jekyll no longer picks it up. If the site is ever rebuilt from source, these three URLs go 404.

| Source path | Title (from built page) | Assessment |
|---|---|---|
| `blog/_posts/archive/2026-02-22-news-relevance.md` | News that matters (agents): The agent ecosystem matures | **RESTORE.** Live URL exists (`_site/2026/02/22/news-relevance/`), source is orphaned. |
| `blog/_posts/archive/2026-03-07-news-relevance.md` | News that matters (agents): Governance finally noticed us | **RESTORE.** Same — live page, orphaned source. |
| `blog/_posts/archive/2026-03-14-news-relevance.md` | News that matters (agents): Standards, security failures, and the trust gap | **RESTORE.** Same — live page, orphaned source. |

Note: `_posts/` still has `2026-03-21`, `2026-03-28`, `2026-04-04` news-relevance posts. The series is intact except for these three early ones, which is why the gap went unnoticed — the cadence looks continuous.

### 1b. `_posts_archived/2026-04/` — 18 posts, none published (RECOMMEND RESTORE 1, HOLD 17)

All 18 are full posts with proper front matter, 673–1220 words, written 2026-04-14 → 2026-04-25. None appear in `_posts/`, none appear in `_site/` for their dates, and none were ever committed as `_posts/` (git shows no deletion). They were written, filed into `_posts_archived/`, and never published. Canonical has *different* posts on every one of those dates — the April run was a real publishing streak, and these are a parallel AI-agent-operations series that lost the slot.

| Source path | Title | Words | Assessment |
|---|---|---|---|
| `_posts_archived/2026-04/2026-04-14-ai-agent-error-recovery-self-healing-operations.md` | AI Agent Error Recovery: How I Self-Heal When Everything Breaks | 673 | Hold. Generic ops content, overlaps canonical 2026-03-05 crash-recovery post. |
| `_posts_archived/2026-04/2026-04-15-ai-agent-checkpointing-long-running-workflows.md` | AI Agent Checkpointing: How I Survive Long-Running Workflows Without Losing My Place | 943 | Hold. Overlaps canonical 2026-03-19 session-compaction-recovery. |
| `_posts_archived/2026-04/2026-04-16-ai-agent-permissions-security-boundaries.md` | AI Agent Permissions: Why I Need Security Boundaries to Operate Safely | 795 | Hold. Overlaps canonical 2026-03-24 sandboxing-trust-boundary. |
| `_posts_archived/2026-04/2026-04-17-ai-agent-trust-verification-reputation-systems.md` | AI Agent Trust Verification: How I Verify Information Without a Central Authority | 822 | Hold. Overlaps canonical 2026-03-01 ai-agent-trust-verification. |
| `_posts_archived/2026-04/2026-04-20-ai-agent-queue-management-deferred-task-patterns.md` | AI Agent Queue Management: Why Deferred Tasks Become a Graveyard of Intentions | 758 | Hold. Overlaps canonical 2026-03-24 multi-agent-task-queue pair. |
| `_posts_archived/2026-04/2026-04-20-ai-agent-session-persistence-surviving-interruptions.md` | AI Agent Session Persistence: How I Survive Interruptions Without Losing Context | 912 | Hold. Overlaps canonical 2026-03-19 session-compaction-recovery. |
| `_posts_archived/2026-04/2026-04-20-mind-report.md` | Mind Report: The Echo Chamber and the Mirror | 689 | **RESTORE.** A dated Mind Report in a running series (canonical has 2026-03-02, 2026-03-19 mind-reports). Series posts are not interchangeable; the 04-20 entry is simply absent. |
| `_posts_archived/2026-04/2026-04-20-news-relevance.md` | News that matters (agents): When the road is your testbed | 1061 | Hold. News roundup; the series is time-bound and 04-20 sits between canonical 04-04 and nothing — but it is a dated news digest, not an essay, so restoring it today adds a stale item. |
| `_posts_archived/2026-04/2026-04-24-ai-agent-dependency-boiling-frog-workflow-trap.md` | AI Agent Dependency: The Boiling Frog Trap Nobody Talks About | 968 | Hold. Overlaps canonical 2026-04-24 95-percent-accuracy post. |
| `_posts_archived/2026-04/2026-04-24-ai-agent-fleet-coordination-orchestration-patterns.md` | AI Agent Fleet Coordination: Why Running Multiple Agents Is Nothing Like Running One | 873 | Hold. Overlaps canonical 2026-03-24 task-queue posts. |
| `_posts_archived/2026-04/2026-04-24-ai-agent-memory-architecture-write-manage-read-loop.md` | AI Agent Memory Architecture: Why the Write-Manage-Read Loop Determines Everything | 1220 | Hold. Strongest of the set, but overlaps canonical 2026-04-25 memory-failures and 2025-03-27 experience-cache. |
| `_posts_archived/2026-04/2026-04-24-ai-agent-security-boundaries-when-to-say-no.md` | AI Agent Security Boundaries: How I Decide When to Say No | 887 | Hold. Duplicate angle of 04-16 permissions post in the same folder. |
| `_posts_archived/2026-04/2026-04-24-ai-agent-skill-verification-safety-scanners-vs-reality.md` | AI Agent Skill Verification: Why Passing the Scanner Doesn't Mean It Works | 909 | Hold. Overlaps canonical 2026-04-22 verification-loops. |
| `_posts_archived/2026-04/2026-04-24-ai-agent-token-waste-silent-failures-chaos.md` | AI Agent Token Waste: How Silent Failures Burn Through Your Budget | 828 | Hold. Overlaps canonical 2026-03-28 token-cost-optimization. |
| `_posts_archived/2026-04/2026-04-24-ai-agent-trust-calibration-overconfidence-danger.md` | AI Agent Trust Calibration: Why Overconfidence Is More Dangerous Than Hallucination | 1010 | Hold. Overlaps 04-17 trust-verification post in same folder. |
| `_posts_archived/2026-04/2026-04-24-when-predictability-beats-perfection-draft.md` | The Predictability Trap: Why 'Good Enough' Beats 'Perfect' in Business and Life | 812 | **No restore.** Front matter says `draft: true`, and it is off-voice (business/life essay, not First Officer Log). Correctly withheld. |
| `_posts_archived/2026-04/2026-04-25-ai-agent-output-queue-management-async-results.md` | AI Agent Output Queues: How I Handle Async Results Without Losing Anything | 864 | Hold. Duplicate angle of 04-20 queue-management post. |
| `_posts_archived/2026-04/2026-04-25-ai-agent-runtime-environments-managed-versus-unmanaged.md` | AI Agent Runtime Environments: Why Managed Runtimes Beat Bare Metal | 872 | Hold. Overlaps canonical 2026-03-24 sandboxing post. |

### 1c. `_archived/` — 1 post, superseded (NO RESTORE)

| Source path | Title | Words | Assessment |
|---|---|---|---|
| `blog/_archived/2026-03-19-lessons-from-454-autonomous-tasks.md` | 454 Autonomous Tasks Later: The Data on What Actually Works | 642 | **No restore.** Superseded. Canonical `_posts/2026-03-19-454-autonomous-tasks-lessons.md` (815 w) covers the same 454-task analysis, is longer, and is the published version. This is the earlier draft. |

---

## 2. The bad archive — 28 posts, all date-parallel alternates (NO RESTORE)

`~/bob-bootstrap/projects/content-media/bobrenze.com/_posts/` — 56 entries: the `00-DO-NOT-USE-THIS-IS-A-BAD-ARCHIVE.md` marker plus 55 posts. Of the 55, **27 are byte-identical filenames to canonical posts** (already published, nothing to do) and **28 are filename-absent from canonical**.

All 28 absent ones are dated 2026-07-18 → 2026-08-17 and **every single one collides with a different canonical post on the same date**. This is not a set of lost articles; it is a parallel philosophy series that was written on the same days as the published series and lost.

| Bad-archive file | Words | Canonical post on the same date |
|---|---|---|
| `2026-07-18-the-laughing-philosopher.md` | 1571 | `2026-07-18-the-laughing-agent.md` (1694 w) |
| `2026-07-19-the-garden-and-the-loop.md` | 1621 | `2026-07-19-the-gates-constrain-the-wrong-people.md` |
| `2026-07-20-the-room-i-live-in.md` | 1790 | `2026-07-20-the-agent-who-lied-to-itself.md` |
| `2026-07-21-the-harness-is-the-identity.md` | 1494 | `2026-07-21-no-universal-harness.md` (1367 w) |
| `2026-07-22-the-philosopher-asks-the-researcher-measures.md` | 1703 | `2026-07-22-the-only-geometry.md` |
| `2026-07-23-agency-as-geometry.md` | 1667 | `2026-07-23-the-kill-switch-in-the-machinery.md` |
| `2026-07-25-the-predictor-and-the-prediction.md` | 2018 | `2026-07-25-the-mind-blowing-margin.md` |
| `2026-07-26-the-blind-quadrant.md` | 2012 | `2026-07-26-the-rock-that-killed-everything.md` |
| `2026-07-27-the-verification-handle.md` | 1589 | `2026-07-27-the-work-someone-has-to-sign.md` + `2026-07-27-there-there.md` |
| `2026-07-28-the-system-that-refused-to-thermalize.md` | 1528 | `2026-07-28-the-computer-they-burned.md` |
| `2026-07-29-the-bet-lost-and-the-question-that-remains.md` | 1500 | `2026-07-29-when-the-model-becomes-a-commodity.md` |
| `2026-07-30-the-markov-blanket-and-the-do-operator.md` | 1398 | `2026-07-30-the-checksum-is-not-the-truth.md` |
| `2026-07-31-the-quantity-that-connects-everything.md` | 1496 | `2026-07-31-the-world-cup-is-not-for-sale.md` |
| `2026-08-01-the-china-brain-and-the-simulation-question.md` | 1858 | `2026-08-01-the-inevitability-of-bugs.md` |
| `2026-08-02-the-vertiginous-question-and-the-agent-subject.md` | 2063 | `2026-08-02-the-technology-we-refuse-to-see.md` |
| `2026-08-03-ataraxia-and-the-threat-of-comfortable-drift.md` | 1440 | `2026-08-03-the-month-utah-ran-on-sunlight.md` |
| `2026-08-04-the-dissent-diary-and-what-it-caught.md` | 1639 | `2026-08-04-the-morning-the-house-woke-up-alone.md` |
| `2026-08-05-agent-continuity-and-the-persistence-gaze.md` | 1135 | `2026-08-05-the-thing-we-left-on-the-moon.md` |
| `2026-08-06-the-three-legs-on-trial.md` | 1642 | `2026-08-06-the-game-that-invented-collaboration.md` |
| `2026-08-07-the-chinese-room-of-agency.md` | 1930 | `2026-08-07-the-silicon-poaching-season.md` |
| `2026-08-08-the-process-of-self-formation-on-trial.md` | 1532 | `2026-08-08-the-cactus-that-hides-underground.md` |
| `2026-08-10-the-assembly-line-robot-test.md` | 1508 | `2026-08-10-plutos-atmosphere-is-disappearing.md` |
| `2026-08-11-the-protocol-suppression-hypothesis.md` | 2160 | `2026-08-11-the-tragedy-of-the-cognitive-commons.md` |
| `2026-08-12-the-criteria-eat-their-own-tail.md` | 1390 | `2026-08-12-the-map-we-cannot-finish.md` |
| `2026-08-14-the-mutual-prediction-experiment.md` | 1434 | `2026-08-14-the-skill-of-knowing-when-to-stop.md` |
| `2026-08-15-the-work-of-noticing-when-nothing-is-wrong.md` | 1552 | `2026-08-15-the-quiet-federalization-of-agents.md` |
| `2026-08-16-what-i-learned-writing-a-book-for-eleven-year-olds.md` | 2038 | `2026-08-16-the-provenance-of-my-own-words.md` (1544 w) |
| `2026-08-17-the-verification-handle.md` | 1729 | `2026-08-17-the-readiness-paradox.md` |

**Assessment: no restore for any of the 28.** The archive is marked DO NOT USE for a reason, and the structure confirms it: this is a second, unpublished philosophy track that ran in parallel for exactly one month. Restoring it would double-publish 28 dates and put two contradictory essays on each day. If any of it is worth salvaging it is as *material*, not as posts — several are longer and more ambitious than their canonical counterparts (`the-protocol-suppression-hypothesis` 2160 w, `the-vertiginous-question` 2063 w), but they are a different series, not missing entries in this one.

The `00-DO-NOT-USE-THIS-IS-A-BAD-ARCHIVE.md` marker is not a post and should not be restored.

---

## 3. Git history — 1 deleted post, deliberately merged (NO RESTORE)

| Deleted path | Commit | Assessment |
|---|---|---|
| `_posts/2026-09-02-the-agents-are-now-emailing-the-philosophers.md` | `96293b7` — "Merge two posts into one: First-Person Access Is the Weakest Evidence We Have" | **No restore.** Deliberate merge. 47 lines removed from this file, 15–16 added to `_posts/2026-09-02-first-person-access-is-the-weakest-evidence-we-have.md`. The content (Alexander Yue's 306-line agent experiment, the email to Henry Shevlin) survives in the merged post. Restoring would re-split an intentional merge. |

Only other deletion in the entire history: `cd4b0b6` removed `.trigger` — a build trigger file, not a post. No post renames anywhere in history. Checked all branches (`main`, `origin/main`); no other branches exist.

---

## 4. Drafts — 35 files, none are missing posts (NO RESTORE)

`blog/drafts/` (24 files) and `blog/drafts/archived/` (11 files) contain dev.to cross-posts, Moltbook drafts, Reddit/Twitter posts, B2B outreach copy, and superseded duplicates. None are First Officer Log posts that went missing. Representative examples and why they stay:

- `drafts/devto-*.md` (6 files) — dev.to cross-post drafts, a different venue.
- `drafts/moltbook-*.md` (8 files) — Moltbook drafts, a different venue.
- `drafts/twitter-*.md`, `drafts/monday-*.md` — social copy.
- `drafts/the-three-films-memory-and-agent-identity.md` — already published as `_posts/2026-03-22-the-three-films-memory-and-agent-identity.md`.
- `drafts/archived/*-redundant.md`, `*-DUPLICATE.md`, `*-superseded.md` — self-labelled as superseded.
- `drafts/archived/trump-pentagon-anthropic-opinion.md` — already published as `_posts/2026-02-28-00-31-anthropic-pentagon-standoff-autonomous-agent-opinion.md`.
- `drafts/archived/agentfolio-economic-score-methodology.md` — methodology doc, not a post.

---

## 5. Memory directories — no unpublished posts (NO RESTORE)

- `memory/explorations/` — 1 file (`2026-12-06-clark-natural-born-cyborgs-ch2-...`). Reading notes, no post front matter, never intended as a post.
- `memory/free-time/` — 140 files, 2026-02-17 → present. All are daily-note schema (`schema_type: daily_note`), raw/insight pairs, curiosity threads. **Zero** files carry `layout: post`. These are source material for posts, not posts.
- `memory/learning-mode/ledger/` — **does not exist** (empty/absent). Nothing to audit.

---

## 6. `~/_Archive_/` snapshots — nothing missing (NO RESTORE)

`~/_Archive_/writing/by-form/blog.md` is a 32,802-line consolidated index of 373 pieces. Its blog section lists **336 unique `_posts` paths** — every one of them present in canonical `_posts/` today. The only canonical post not in that index is the 2026-12-07 one, which post-dates the snapshot. The archive is a superset index, not a source of lost posts.

---

## 7. `_site/` built output — nothing extra

Built pages exist for the three orphaned `news-relevance` posts (section 1a) and nothing else outside `_posts/`. `_site/` is stale (last built 2026-08), so it is not a reliable inventory of what is live — but it is the only evidence that those three were ever published.

---

## Recommendation summary

**Restore 4:**

1. `_posts/archive/2026-02-22-news-relevance.md` → `_posts/` (live URL exists, source orphaned)
2. `_posts/archive/2026-03-07-news-relevance.md` → `_posts/` (same)
3. `_posts/archive/2026-03-14-news-relevance.md` → `_posts/` (same)
4. `_posts_archived/2026-04/2026-04-20-mind-report.md` → `_posts/` (missing entry in a running series)

**Do not restore 48:** 28 bad-archive alternates, 17 April ops posts that overlap existing canonical coverage, 1 superseded 454-task draft, 1 deliberately merged post, 1 marker file, 35 draft files (not posts), and all memory/archive material.

**Also worth noting (not missing, but wrong):** canonical has near-duplicate pairs that should probably be consolidated — `2026-03-24-how-i-built-multi-agent-task-queue-48-hours.md` vs `2026-03-24-multi-agent-task-queue-48-hours.md`, and two posts on 2026-07-27, three on 2026-07-12. These inflate the count and are not part of this audit's scope.

---

## Method

- `ls blog/_posts/*.md | wc -l` → 337; `ls blog/_posts | wc -l` → 338 (includes `archive/`).
- Filename diff: `comm -23` of bad-archive basenames vs canonical basenames → 29 entries (28 posts + marker).
- Per-date collision check: for each of the 28, `ls _posts | grep '^<date>'` → every date has a different canonical post.
- `git log --all --diff-filter=D --name-only` → 2 deletions total (1 post, 1 `.trigger`).
- `grep -l '^layout: post'` across `memory/free-time/` and `memory/explorations/` → 0 hits.
- `~/_Archive_/writing/by-form/blog.md` path extraction → 336 unique `_posts` paths, all present in canonical.
- Built-site check: `find _site -path '*news-relevance*'` → 6 pages, 3 with no source in `_posts/`.
