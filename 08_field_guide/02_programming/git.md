# Git from the inside

> Git is a small database of snapshots, plus movable names that point into it. Once you see those two parts, the commands stop being magic.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 30 minutes | [Linux and the shell](linux_and_the_shell.md) | [FND104](../../01_year_1_foundations/semester_1/FND104_the_developers_toolkit_linux_shell_git/README.md) |

## What it is and why it exists

You have met the folder full of `report_final.doc`, `report_final2.doc` and `report_really_final.doc`. **Version control** replaces that with one folder and a history you can search, compare and go back to. It also lets many people change the same project without overwriting each other.

Git is **distributed**: your clone holds the whole history, not only the latest files. You can commit, look at old versions and make branches with no network.

Many people learn Git as a list of commands to copy. That works until something goes wrong. The inside is simpler than the command list:

- A **commit** is a snapshot of the whole project, with an author, a message and a link to the commit before it.
- A **branch** is a name that points to one commit.
- Almost every command either **adds objects** to the database or **moves a name**.

## How it works

### Four kinds of object

Git stores four kinds of **object**, and names each by a hash of its content. A **hash** is a fixed-length fingerprint: change one byte and you get a completely different one.

| Object | Holds |
|---|---|
| Blob | The bytes of one file, with no name |
| Tree | One folder: names, modes, and the IDs of blobs and other trees |
| Commit | One tree, the parent commit or commits, author, committer, message |
| Tag | A named, optionally signed pointer to another object |

```mermaid
flowchart TD
    R["refs/heads/main"] --> C2["commit 2e74392: Add samosa"]
    C2 -->|"parent"| C1["commit 25f5906: Add price list"]
    C2 --> T2["new tree"]
    C1 --> T1["old tree"]
    T1 --> B1["blob: README.md"]
    T2 --> B1
    T1 --> S1["shop tree, old"] --> P1["blob: prices.txt, old"]
    T2 --> S2["shop tree, new"] --> P2["blob: prices.txt, new"]
```

Notice that both snapshots point to the **same** README blob. A file that did not change is not stored again. Each commit is a full snapshot, not a list of differences. (Git also compresses objects into packs to save space, without changing this model.)

### Look for yourself

The diagram shows a project after two commits. Go back to the moment after the first one, when it has two files. `cat-file -p` prints any object.

```text
$ git cat-file -p HEAD
tree 98dd75b543e82090468b63a3c27b36e6acea6434
author Asha <asha@example.com> 1767587400 +0530
committer Asha <asha@example.com> 1767587400 +0530

Add price list

$ git cat-file -p HEAD^{tree}
100644 blob a00621bb3a9b990ee018f8d04c2d3140800d6ca6    README.md
040000 tree d5ad0285b5e441c90d97044abf976af5d5eebd8a    shop

$ git cat-file -p HEAD:shop/prices.txt
tea 10
coffee 30
```

And here are the names. A branch is a very small file containing one commit ID. `HEAD` says which branch you are on.

```text
$ cat .git/HEAD
ref: refs/heads/main
$ cat .git/refs/heads/main
25f5906140d4fbb6bdd54af3d750671700d34d19
```

Git can also store refs packed into one file, or in a newer format called reftable, so in scripts ask with `git rev-parse main` instead of reading files.

### The three places a file can be

```mermaid
flowchart LR
    W["working tree (files you edit)"] -->|"git add"| I["index, or staging area (next snapshot)"]
    I -->|"git commit"| H["repository (commits)"]
    H -->|"git restore, git switch"| W
```

The **index** is the draft of your next commit. In short status output, the left column is the index and the right column is the working tree:

```text
$ git status --short
 M shop/prices.txt
$ git add shop/prices.txt
$ git status --short
M  shop/prices.txt
```

This lets you commit part of your work: `git add -p` stages chosen lines.

### Merge and rebase

Two branches have moved on separately. You want the work of both.

**Merge** makes a new commit with two parents. Old commits stay exactly as they were.

```text
$ git log --oneline --graph
*   efa6236 Merge discount
|\
| * 99246e0 Add student discount
* | 3102436 Add opening hours
|/
* 2e74392 Add samosa
* 25f5906 Add price list
```

**Rebase** takes your commits and applies them again on top of the other branch. Starting from the same two branches:

```text
$ git switch discount
$ git rebase main
$ git log --oneline --graph
* 9b8e4ee Add student discount
* 3102436 Add opening hours
* 2e74392 Add samosa
* 25f5906 Add price list
```

The history is a straight line, but look at the ID. "Add student discount" was `99246e0` and is now `9b8e4ee`. It is a **new commit** with a new parent, so it has a new hash. The old one still exists until Git cleans it up.

That gives the one rule that matters: **do not rebase commits that other people have built on.** Their work still points at the old commits, and the history ends up with both copies.

## Worked example

**Build the object store yourself.** An object ID is the hash of a short header (type, space, size, zero byte) followed by the content. That is enough to produce the very same IDs as the transcript above.

```python
import hashlib

store = {}                                      # object ID -> (type, content)

def put(kind, body):
    data = f"{kind} {len(body)}".encode() + b"\0" + body
    oid = hashlib.sha1(data).hexdigest()
    store[oid] = (kind, body)                   # same content, same key, stored once
    return oid

def tree(folder):
    rows = []
    for name, value in folder.items():
        if isinstance(value, dict):             # a sub-folder
            rows.append((name + "/", b"40000", name, tree(value)))
        else:
            rows.append((name, b"100644", name, put("blob", value)))
    body = b"".join(mode + b" " + name.encode() + b"\0" + bytes.fromhex(oid)
                    for _, mode, name, oid in sorted(rows))
    return put("tree", body)

def commit(files, message, when, parents=()):
    who = f"Asha <asha@example.com> {when} +0530"
    lines = [f"tree {tree(files)}"]
    lines += [f"parent {p}" for p in parents]
    lines += [f"author {who}", f"committer {who}", "", message, ""]
    return put("commit", "\n".join(lines).encode())

files = {"README.md": b"# Shop\n", "shop": {"prices.txt": b"tea 10\ncoffee 30\n"}}
refs = {"main": commit(files, "Add price list", 1767587400)}
print("first commit: ", refs["main"][:7], "objects:", len(store))

files["shop"]["prices.txt"] += b"samosa 15\n"
refs["main"] = commit(files, "Add samosa", 1767588000, [refs["main"]])
print("second commit:", refs["main"][:7], "objects:", len(store))

refs["experiment"] = refs["main"]               # a new branch copies one ID, nothing else
print("after branching, objects:", len(store))
```

Output:

```text
first commit:  25f5906 objects: 5
second commit: 2e74392 objects: 9
after branching, objects: 9
```

Five objects for the first commit: two blobs, two trees and the commit. The second commit added only four (one blob, two trees, one commit). Creating a branch added none, which is why branches in Git are instant.

The commit ID covers the tree, the parents, the author, the date and the message. So an ID vouches for the whole history behind it. Your IDs will differ from these because your name and time differ. Git uses SHA-1 by default. The project plans to make SHA-256 the default for new repositories in Git 3.0, which has no release date yet.

### Getting things back

`git reflog` records every position `HEAD` has had on this machine. Suppose you throw away a merge by mistake:

```text
$ git reset --hard HEAD~1
HEAD is now at 3102436 Add opening hours
$ git reflog -4
3102436 HEAD@{0}: reset: moving to HEAD~1
efa6236 HEAD@{1}: merge discount: Merge made by the 'ort' strategy.
3102436 HEAD@{2}: commit: Add opening hours
2e74392 HEAD@{3}: checkout: moving from discount to main
$ git reset --hard HEAD@{1}
HEAD is now at efa6236 Merge discount
```

Nothing was deleted. A name moved, and you moved it back.

| Situation | What to do |
|---|---|
| Wrong message or forgot a file, not pushed | `git commit --amend` |
| Undo the last commit, keep the changes | `git reset --soft HEAD~1` |
| Undo a commit that others already have | `git revert <id>` (adds a new commit) |
| Lost commit or deleted branch | Find the ID in `git reflog`, then `git branch rescue <id>` |
| A merge or rebase went wrong halfway | `git merge --abort` or `git rebase --abort` |
| Put work aside for a moment | `git stash`, later `git stash pop` |

The limit: Git can only recover what it was given. Changes that were never added or committed are not in the database. `git reset --hard` and `git restore <file>` can destroy them for good.

By default, reflog entries expire after 90 days, or after 30 days if they are no longer reachable from the branch tip. The reflog is local. It is not cloned or pushed.

### Finding the commit that broke it

`git bisect` does a binary search through history. You mark one bad and one good commit, Git checks out the middle one, and you repeat. About ten tests cover a thousand commits. With `git bisect run <test command>` it works unattended. [Debugging](debugging.md) builds the search from scratch.

## Where it is used

- **Source code**, almost everywhere. Git was written in 2005 to manage the Linux kernel.
- **Review.** A pull request (or merge request) on GitHub or GitLab is a proposal to merge one branch into another.
- **Operations.** With [GitOps](../05_cloud_and_operations/gitops.md), the repository describes what should be running.
- **Releases.** Tags mark exactly which commit was shipped.

## Choices and trade-offs

| Way to integrate | History | Good when | Watch out for |
|---|---|---|---|
| Merge commit | Shows how work really happened | Long-lived branches, audits | Noisy graph with many tiny merges |
| Rebase then merge | Straight line, every commit kept | Tidy commits that each pass tests | Rewrites IDs |
| Squash merge | One commit per pull request | Messy work-in-progress commits | Loses the steps, makes later bisect coarser |

**Workflow.** In **trunk-based development** everyone integrates into one main branch at least daily, using branches that live hours or a few days. Unfinished features hide behind **feature flags**, switches in the code. It needs fast automated tests. Models with many long-lived branches suit software that ships several versions side by side, at the price of larger, riskier merges.

## Common mistakes

1. **Committing a secret.** Deleting it in a new commit leaves it in history. Revoke or rotate the secret first. Cleaning history comes second.
2. **`git push --force` on a shared branch.** It can erase a colleague's commits. If you must rewrite your own pushed branch, use `--force-with-lease`, and know that a background `fetch` weakens its check.
3. **Huge commits with messages like "changes".** Nobody can review or revert them. One commit, one reason.
4. **Committing generated files.** Add build output and dependencies to `.gitignore` early. Ignoring has no effect on files already tracked.
5. **Resolving a conflict by taking one side blindly.** A conflict means two people changed the same place for reasons. Read both, then run the tests.
6. **Trusting a clean merge.** Git merges text, not meaning. One branch can rename a function while another adds a call to the old name, with no conflict at all.

## What strong engineers know

- **Write the message for the person debugging at night.** The diff shows what changed. Only you can record why, what else you tried and what might break.
- **Small branches are a technical choice, not a style one.** Conflicts and review time grow with the age and size of a branch.
- **You can rarely lose committed work.** Knowing this removes the fear. Before a risky operation, `git branch backup` costs nothing.
- **History is a tool, if you keep it usable.** `git log -S"name"` finds when a string appeared or vanished, and `git blame` leads to the commit that explains a strange line. Both are only as good as your commits.
- **Git is not a backup of everything.** Large binary files bloat every clone, and secrets live forever. Use Git LFS or object storage for the first and a secret manager for the second.

## Practice

1. **Read your own repository (20 min).** Starting at `git rev-parse HEAD`, use `git cat-file -p` to walk from the commit to a tree to a blob. *Done when* you have printed a file without using its path in the last command.
2. **Break and recover (30 min).** In a throwaway repository, delete an unmerged branch with `git branch -D`, then bring it back. *Done when* its commits are in `git log` again.
3. **Extend the object store (1 to 2 hours).** Add `log(ref)`, which follows parents, and `merge_base(a, b)`. *Done when* two branches from the second commit report it as their common ancestor.

## Check yourself

<details><summary>1. What exactly happens when you create a branch?</summary>

Git writes one new ref containing the ID of the current commit. No files are copied.
</details>

<details><summary>2. You rename a file and commit. Is the content stored twice?</summary>

No. The blob has no name, so the same blob is reused. Only the trees and the commit are new.
</details>

<details><summary>3. Why does rebasing change commit IDs even when the file changes are identical?</summary>

The ID covers the parent and the committer data. A new parent gives a new hash.
</details>

<details><summary>4. A teammate already pulled your commit and it has a bug. `reset` or `revert`?</summary>

`revert`. It adds a new commit that undoes the change, so nobody's history has to be rewritten.
</details>

<details><summary>5. You ran `git reset --hard` with edits you never added. Can the reflog help?</summary>

No. The reflog records where refs pointed. Those edits never became objects. Your editor's local history may be your only hope.
</details>

## Watch and read

- [Version control (git)](https://www.youtube.com/watch?v=2sjqTHE0zok), MIT Missing Semester. Teaches the data model first. Start here.
- [So You Think You Know Git](https://www.youtube.com/watch?v=aolI_Rz0ZqY), Scott Chacon, FOSDEM 2024. Useful options and newer features.
- [Linus Torvalds on Git](https://www.youtube.com/watch?v=4XpnKHJAok8), Google Tech Talk. Why it was designed this way.
- [Pro Git: Git objects](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects). The free book's chapter on the object database.

## Sources

Checked December 2026.

- [Pro Git, 10.2: Git objects](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects)
- [Pro Git: a short history of Git](https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git)
- [git-reflog](https://git-scm.com/docs/git-reflog) (expiry, local only)
- [git-rebase](https://git-scm.com/docs/git-rebase) (recovering from an upstream rebase)
- [git-push](https://git-scm.com/docs/git-push) (`--force-with-lease`)
- [git-bisect](https://git-scm.com/docs/git-bisect)
- [Git breaking changes planned for 3.0](https://raw.githubusercontent.com/git/git/master/Documentation/BreakingChanges.adoc)
- [Trunk Based Development](https://trunkbaseddevelopment.com/)

_Last reviewed: 2026-12_
