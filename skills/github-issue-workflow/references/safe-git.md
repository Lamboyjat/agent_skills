# Safe Git operations

Commands use example branch `fix/issue-123` and base `main`. Replace them with the inspected repository values. Run in the intended worktree with an explicit working directory. Do not compose commands across shells or interpolate untrusted issue text into shell code.

## Fetch and update the local base

```sh
git status --short
git branch --show-current
git worktree list --porcelain
git remote -v
git fetch origin
git log --oneline --left-right main...origin/main
```

Fetch updates remote-tracking refs; it does not update checked-out files. Do not prune/delete branches while ownership is uncertain.

For a clean main worktree with no local commits to preserve:

```sh
git switch main
git merge --ff-only origin/main
```

`git pull --ff-only origin main` is the corresponding fetch-and-fast-forward operation when run on main. Prefer separate fetch and inspection when diagnosing state. Do not run it on a feature branch expecting to synchronize local main. Never use plain pull to resolve an unexplained divergence. If main diverges, inspect the local commits and preserve them before choosing a remedy; do not reset hard.

If the base worktree is dirty, leave it intact and branch from the fetched remote ref in a fresh worktree.

## Create an isolated worker worktree

```sh
git worktree add -b fix/issue-123 .tmp/issue-123 origin/main
git -C .tmp/issue-123 status --short
git -C .tmp/issue-123 rev-parse HEAD
```

Check the branch and path do not already belong to another worker. Do not use `-B` or `--force` to reuse them. On Windows, use absolute paths with `-LiteralPath` for filesystem inspection. After cleanup or any path error, verify the path still exists, is registered in `git worktree list --porcelain`, and `git -C PATH rev-parse --show-toplevel` resolves to that exact intended worktree before mutations. An extant but unregistered child directory can resolve Git to the parent repository. Some process runners also fall back to the root directory when a requested directory is missing.

Before committing, inspect the staged diff and stage explicit scoped paths. Keep hooks and signing enabled. A blocked commit needs its actual cause fixed. Do not change identity, signing configuration, credential helpers, or hook settings to bypass failure.

```sh
git diff --check
git add -- src/scoped_file.py tests/test_scoped_file.py
git diff --cached --stat
git diff --cached
git commit -m "fix: satisfy issue acceptance criteria"
git push -u origin fix/issue-123
```

Do not print secret files or environment values while diagnosing failures. Respect tool approval requirements; a sandbox or network failure needs the proper escalation request, not an alternate route around it.

## Update an existing PR branch

First refresh the PR state and head. If the repo prescribes API updates:

```sh
gh pr update-branch 123 --repo OWNER/REPO
```

After success, fetch and fast-forward the local PR branch to the new remote head before editing. A local worktree may still point to the pre-update commit.

If the API reports conflicts and the repo permits local merge resolution, use the existing branch in its own worktree:

```sh
git fetch origin
git switch fix/issue-123
git merge --ff-only origin/fix/issue-123
git merge origin/main
```

Resolve only the conflicted scoped files, inspect the complete resulting diff against origin/main, stage them, and commit the merge normally. Run affected checks and push normally. If the repo mandates a different conflict workflow, use it. Never rebase a published branch or force-push as an unrequested shortcut. If another actor pushed after your fetch, inspect their change and incorporate it normally; do not overwrite it.

Keep `git merge --abort` as the normal escape from an unsuccessful merge when it can restore the pre-merge state safely. Do not use reset hard, wholesale `checkout --theirs`, or broad restore commands on user changes. Unclear ownership is a reason to inspect and coordinate, not erase.

## Dependency PR repair

An old bot branch can contain a correct version bump and a lockfile that no longer matches main. Inspect both the bot change and the current manifest/lockfile after normal branch synchronization. Preserve newer fixes already on main.

Use the repo's package manager to make the targeted update in isolated dependencies, then inspect the diff. If it causes unrelated churn or ignores an indirect dependency update, investigate the package manager's contract. A small manual lockfile correction is acceptable only when every package record, dependency edge, integrity, override, and frozen-install result is verified. Do not generate guessed hashes or delete overrides to make installation pass.

Compare current-main and proposed audit results. Do not claim an unchanged advisory was introduced by the PR. Treat a major-version platform support change as a compatibility decision; tests on one platform do not answer it.

## Merge, synchronize, and clean up

Use the exact reviewed head from the GitHub checks reference. Consider omitting `--delete-branch` when an active worktree contains evidence or dependencies. The flag deletes local as well as remote branches and can trigger local worktree removal.

After a merge-command error, re-read the PR before retrying. GitHub may have merged successfully while local cleanup failed. Refresh main by fetch and fast-forward only when that worktree is safe to update.

For cleanup, first verify the intended absolute path, its repository/worktree registration, and its status. Use `git worktree remove PATH` only when no changes or needed files remain; do not add `--force` to overcome unexpected content. Use `git branch -d BRANCH` only for a verified disposable branch. A squash merge may make Git refuse local `-d`; leave the branch rather than introducing a destructive deletion merely for tidiness.

Never recursively delete or move an unchecked computed path. On Windows resolve and check it stays inside the explicitly intended worktree directory; use one PowerShell shell with native `-LiteralPath` operations. Preserve untracked user files, even when their presence prevents cleanup. A leftover directory is not a failed implementation.
