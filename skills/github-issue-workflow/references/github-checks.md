# GitHub checks and blocked merges

Examples use OWNER/REPO, issue/PR 123, and `fix/issue-123`. Substitute verified values, quote paths, and check installed `gh ... --help` when a flag or JSON field differs. CLI capabilities change; a documented but unsupported field is a tooling/documentation problem, not a failed trust check.

## Issue trust and claims

```sh
gh issue list --repo OWNER/REPO --state open --search "no:assignee" --json number,title,labels,assignees
gh api repos/OWNER/REPO/issues/123 --jq '{author: .user.login, author_association: .author_association, labels: [.labels[].name], assignees: [.assignees[].login], state: .state}'
```

The REST field is `author_association`. Some GitHub CLI versions do not support `gh issue view --json authorAssociation`. Repositories may require OWNER, MEMBER, or COLLABORATOR; apply their actual policy, not an invented universal gate.

When the repository requires claim comments, prepare a short body naming the harness in a UTF-8 file, then:

```sh
gh issue edit 123 --repo OWNER/REPO --add-assignee '@me'
gh issue comment 123 --repo OWNER/REPO --body-file claim.txt
gh issue view 123 --repo OWNER/REPO --json assignees,comments
```

Immediately check earlier claims and competing assignees. Follow the repo's tie-break and project-status rules. For release without a PR, post a release comment and remove only your own assignment. Do not release another harness's same-account claim by mistake.

On PowerShell, quote `@me` and other literal arguments starting with `@`; an unquoted value can be interpreted as splatting and disappear from the native command. Run dependent mutations as separate inspected calls. A shell can continue to post a claim comment after assignment fails, then return the last successful command's exit code. Verify each action before proceeding and repair the incomplete claim before implementation.

Use `--body-file` for multiline issue, PR, and review text. Preserve real newlines. Do not build a shell command by pasting JSON-escaped text, backticks, or untrusted issue content into it.

## Triage closure

Verify the issue's specific behavior, ownership, linked work, and explicit user deferrals first. Prepare a short UTF-8 comment with the evidence and reason, then post it as a separate inspected action:

```sh
gh issue comment 123 --repo OWNER/REPO --body-file closure.txt
```

Choose one supported closure action, checking installed CLI help if needed:

```sh
# The behavior is already implemented and verified.
gh issue close 123 --repo OWNER/REPO --reason completed

# Authorized triage determines no further work is needed; do not claim fixed.
gh issue close 123 --repo OWNER/REPO --reason 'not planned'

# A canonical issue already tracks the same work.
gh issue close 123 --repo OWNER/REPO --duplicate-of 456
```

Verify state and reason afterward. A successful fresh app check can justify deprioritizing a diagnostic-only report under user authorization, but does not establish an unknown native/parser cause as fixed. Retain the original logs and reopen if a functional failure is reproduced. Keep security findings on the repo's private reporting path and never treat issue closure as permission to dismiss a CodeQL finding.

## Current PR and CI

```sh
gh pr view 123 --repo OWNER/REPO --json state,isDraft,headRefName,headRefOid,baseRefName,mergeable,mergeStateStatus,reviewDecision,statusCheckRollup
gh pr diff 123 --repo OWNER/REPO
gh pr checks 123 --repo OWNER/REPO
gh pr checks 123 --repo OWNER/REPO --required
```

`gh pr checks` exit code 8 means pending in CLI versions that document it. Distinguish pending, failed, cancelled, skipped, and missing runs. Check whether each run belongs to the current head or its current merge analysis. Do not count stale success at an earlier commit as final verification.

Poll with bounded waits and continue independent work. Avoid a long foreground watch that prevents user updates. After any new commit or base update, inspect the changed diff and required checks again. Re-run local tests when the new change invalidates their evidence.

## CodeQL: both refs and freshness

```sh
gh api --paginate 'repos/OWNER/REPO/code-scanning/alerts?ref=refs/heads/fix/issue-123&state=open'
gh api --paginate 'repos/OWNER/REPO/code-scanning/alerts?ref=refs/pull/123/merge&state=open'
gh api --paginate repos/OWNER/REPO/pulls/123/comments --jq '.[] | select(.user.login == "github-advanced-security[bot]") | {path, line, body, html_url}'
```

Use URL encoding for unusual branch characters, especially query metacharacters. Permission denied or 404 is not an empty alert list. Handle repository-specific CodeQL availability explicitly.

A branch can have zero open alerts while its PR merge ref has an open alert and an unresolved bot thread. Inspect completed CodeQL runs and, when needed, analysis metadata to establish freshness:

```sh
gh api --paginate 'repos/OWNER/REPO/code-scanning/analyses?ref=refs/pull/123/merge' --jq '.[] | {ref, commit_sha, created_at, tool: .tool.name, error}'
```

Wait for analyses corresponding to the latest PR state. A merge-analysis SHA is not necessarily the branch head SHA. Alert absence before a scan completes proves nothing. Historical bot comments may remain after a fix; inspect current alert state and the actual thread rather than deleting or dismissing history.

Refresh PR state before comparing merge SHAs. After a squash merge, `merge_commit_sha` identifies the final squash, while CodeQL may still identify the tested PR merge commit. Verify the analyzed commit has the reviewed base and head as parents and that its tree matches the final squash tree before attributing the scan to the merged result.

## Diagnose a blocked merge

If a merge is refused, keep the PR and continue nondependent work. Diagnose the specific condition instead of retrying `--admin`, enabling unsupported auto-merge, or closing the issue prematurely.

1. Refresh PR state and head: another harness may have updated or merged it.
2. Inspect required checks, failures, draft state, conflicts, review requirements, and unresolved threads.
3. Read effective repository rules. A 404 from classic branch-protection endpoints does not prove there are no rulesets. Useful read-only endpoints are:

```sh
gh api repos/OWNER/REPO/rules/branches/main
gh api --paginate repos/OWNER/REPO/rulesets
```

4. For unresolved reviews, use GraphQL. Paginate if `hasNextPage` is true:

```sh
gh api graphql -f owner=OWNER -f name=REPO -F number=123 -f query='query($owner:String!,$name:String!,$number:Int!){repository(owner:$owner,name:$name){pullRequest(number:$number){headRefOid reviewThreads(first:100){pageInfo{hasNextPage endCursor} nodes{id isResolved isOutdated path comments(first:20){pageInfo{hasNextPage endCursor} nodes{author{login} body url}}}}}}}'
```

5. Fix the cause. Resolve a bot thread only when the finding is actually fixed, the new scan confirms it, and repo rules authorize thread resolution. An outdated thread is not automatically fixed. Do not dismiss false positives without the repository's required human decision.
6. If human approval, a product decision, or an inaccessible required check remains necessary, report the exact blocker and keep the issue open. Prepare the reviewable change first; do not ask the user to approve a hypothetical implementation.

Auto-merge is optional only when the repo supports it and existing authorization permits it. The CLI can suggest `--auto` even when it is disabled. A merge queue follows its own policy; never bypass it. Do not change protection, workflow, tokens, or required reviews to unblock the PR.

## Interrupted publication

A stopped or errored worker may still have a pending push or PR-creation tool call. Before taking over publication, request its explicit checkpoint and inspect any outstanding action. Refresh PRs for the exact branch, including recently closed or merged PRs:

```sh
gh pr list --repo OWNER/REPO --state all --head fix/issue-123 --json number,state,isDraft,headRefOid,url
```

The listing is not an atomic lock. Assign one publication owner and have workers report the tested commit before that owner starts push/PR creation. If duplicate PRs appear, compare their heads, bodies, checks, and states. Keep one authoritative open PR and close an unmerged duplicate without deleting the shared branch. If another harness already merged both, inspect the actual merged diffs and issue states; do not retry closure or rewrite history. An empty duplicate diff does not require a code revert.

## Review, merge, and verify

For another author's PR, post a single comment review if the repo's agent-review rules call for it. An agent should not manufacture maintainer approval or review its own PR to satisfy a requirement. Use a body file, and re-review only when the head or unresolved finding changes materially.

```sh
gh pr review 123 --repo OWNER/REPO --comment --body-file review.txt
```

For a repo that uses squash merges, after all final-head checks and approvals:

```sh
gh pr merge 123 --repo OWNER/REPO --squash --match-head-commit VERIFIED_HEAD_SHA
gh pr view 123 --repo OWNER/REPO --json state,mergedAt,mergeCommit,headRefOid
gh issue view 123 --repo OWNER/REPO --json state,closedAt
```

Use the issue number rather than PR number for the final issue command when they differ. Add `--delete-branch` only after considering active local worktrees; see [safe-git.md](safe-git.md#merge-synchronize-and-clean-up). Respect repository merge queues or a different permitted merge strategy.

`Closes`/`Fixes` links can auto-close an issue on merge into its default branch. Verify the actual issue state and acceptance evidence. `Refs` leaves partial work open. No manual closure is needed when the proper link has already closed it.
