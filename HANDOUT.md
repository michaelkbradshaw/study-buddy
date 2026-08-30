# Git Lab: Setup, History, and Your First Merge Conflict

**Time:** 60 minutes

Today has two jobs: get you set up with GitHub and an SSH key, and teach you the
half of git you actually need when something goes wrong — reading history,
undoing mistakes, branching, and resolving conflicts.

The sandbox is **study-buddy**, a tiny flashcard quiz. There is a real bug hiding
in its history. You will find it and undo it without deleting anything.

> **Almost everything today works without a GitHub account.** Git runs on your
> laptop; GitHub is just a website that hosts copies. So if your account or your
> SSH key gives you trouble, *keep going with the lab* — you are not blocked, and
> you are not behind. We'll sort the account out as we go.

> **Ground rule:** run `git status` after every command that changes something.
> It is the most useful command in git, and fluency with it is most of what
> separates people who are comfortable with git from people who aren't.

---

## Part 0 — Get the code (3 minutes) · no account needed

Do this first, before anything else. In a terminal, in whatever folder you keep
your coursework:

```
git clone https://github.com/michaelkbradshaw/study-buddy.git
cd study-buddy
git log --oneline
```

You should see six commits. You now have the entire project and its complete
history on your laptop — no account, no login, nothing.

Find out which Python command works on your machine. Try these until one prints
a version; use that one everywhere the handout says `python`:

```
python --version
python3 --version
py --version
```

Tell git who you are, and set two options that will save you pain later:

```
git config --global user.name "Your Name"
git config --global user.email "you@centre.edu"
git config --global pull.rebase false
```

✅ **Checkpoint:** `git status` says `On branch main` and
`nothing to commit, working tree clean`.

---

## Part 1 — Create your GitHub account (10 minutes)

1. Go to <https://github.com/signup>.
2. Use your **Centre email**. Pick a username you'd be comfortable putting on a
   résumé — employers do look, and changing it later breaks links.
3. GitHub emails you a verification code. **Enter it to finish.**

> ⏳ **While you wait for that email, start Part 2.** Don't sit and watch your
> inbox — Part 2 needs no account at all. Come back when the email lands.

If the email hasn't arrived in two minutes, check spam, then click resend.

✅ **Checkpoint:** you can see your profile at
`https://github.com/YOUR-USERNAME`.

---

## Part 2 — Reading history and undoing things (17 minutes) · no account needed

### 2.1 Read the history

```
git log --oneline
git show <paste one of those hashes>
```

Lines starting with `-` were removed; lines starting with `+` were added.

Now the version that will serve you for the rest of your career:

```
git log --oneline --graph --all
```

### 2.2 Working tree vs. staging area

This is the concept most people skip, and it is why git feels confusing. Your
work lives in **three** places: the working tree (your files), the staging area
(what will go into the next commit), and the repository (commits).

Open `README.md`, add a line saying `This line is a mistake.`, and save. Then:

```
git status
git diff
```

`git diff` shows changes that are **not staged**. Now stage it:

```
git add README.md
git diff
git diff --staged
```

> ✏️ **Write down:** why did plain `git diff` go quiet after `git add`? Where did
> the change go?

Now undo it — in two steps, because it's in two places. Unstage, then discard:

```
git restore --staged README.md
git restore README.md
```

✅ **Checkpoint:** `git status` is clean and the mistake line is gone.

> ⚠️ `git restore <file>` **permanently discards** uncommitted changes. It's the
> one command today that can lose work. Git can't recover what it was never told
> about.

### 2.3 Ignore files that shouldn't be tracked

Run the quiz in demo mode, which answers every question for you:

```
python quiz.py --demo
git status
```

Python created `__pycache__/`, and git is offering to track it. Generated files
don't belong in a repository — they're noise in every diff and a source of
pointless conflicts.

Create a file named `.gitignore` containing:

```
__pycache__/
*.pyc
```

Then:

```
git status
git add .gitignore
git commit -m "Add gitignroe"
```

✅ **Checkpoint:** `__pycache__/` has vanished from `git status`. Note that you
*do* commit `.gitignore` — it's a real part of the project.

### 2.4 Fix that typo in the commit message

You haven't pushed, so you can rewrite that commit:

```
git commit --amend -m "Add .gitignore for Python artifacts"
git log --oneline
```

✅ **Checkpoint:** the typo commit is gone — not added to, **replaced**. There's
still only one new commit.

> ⚠️ `--amend` rewrites history. Safe here because the commit exists only on your
> machine. Never amend a commit you've already pushed and shared.

### 2.5 Find the bug

```
python test_scoring.py
```

Two tests fail. A streak of 0 should leave your score alone, but it zeroes it
out. Someone broke the scoring math. Rather than reading every commit, ask git
to search history for the code itself:

```
git log --oneline -S "score * streak"
git show <that hash>
```

`-S` finds commits where the number of occurrences of that string changed — in
other words, the commit that introduced it.

> ✏️ **Write down:** the commit message claims to "simplify" the calculation.
> What did it actually change? What does that tell you about trusting commit
> messages over diffs?

### 2.6 Undo it — safely

Git can build the exact inverse of that commit for you:

```
git revert --no-edit <that hash>
python test_scoring.py
git log --oneline
```

✅ **Checkpoint:** all five tests pass, and you have a **new** commit named
`Revert "Simplify streak bonus calculation"`. The bad commit is still in the
history — nothing was erased. That's the point.

> 💡 **revert vs. reset:** `revert` adds a new commit that undoes an old one, so
> history stays intact and shareable. `reset` moves your branch backwards and
> discards commits. Use `revert` for anything you've pushed.

---

## Part 3 — Create your SSH key (12 minutes)

An SSH key is how your laptop proves it's you without typing a password. It
comes in a pair: a **private** key that never leaves your machine, and a
**public** key you hand to GitHub.

### 3.1 Generate the pair

```
ssh-keygen -t ed25519 -C "you@centre.edu"
```

Press **Enter three times** — accept the default location, and leave the
passphrase empty.

> If it asks whether to **overwrite** an existing key, you already have one.
> Answer `n` and skip to 3.2 using your existing key.

### 3.2 Copy the public key

> 🚨 The file ending in **`.pub`** is the public one — that's the only one you
> ever share. Never send, paste, or upload the file without `.pub`. Anyone who
> has it can act as you.

**Windows, Git Bash:**

```
clip < ~/.ssh/id_ed25519.pub
```

**Windows, PowerShell** (PowerShell rejects `<`, so it needs a pipe instead):

```
Get-Content ~/.ssh/id_ed25519.pub | clip
```

**macOS:**

```
pbcopy < ~/.ssh/id_ed25519.pub
```

If neither works, just print it and copy by hand — select the whole thing, from
`ssh-ed25519` through the end:

```
cat ~/.ssh/id_ed25519.pub
```

### 3.3 Give it to GitHub

1. GitHub → click your avatar (top right) → **Settings**
2. **SSH and GPG keys** in the left sidebar
3. **New SSH key**
4. Title: something like `My laptop`. Key type: **Authentication Key**.
5. Paste into the **Key** box → **Add SSH key**

### 3.4 Test it

```
ssh -T git@github.com
```

The first time, it asks whether to trust GitHub's fingerprint. Type `yes` and
press Enter. Then you should see:

```
Hi YOUR-USERNAME! You've successfully authenticated, but GitHub does not
provide shell access.
```

✅ **That is success**, despite how it reads. "No shell access" just means you
can't get a terminal *on GitHub's servers* — which you never wanted. Seeing your
own username is the part that matters.

> If it says `Permission denied (publickey)`, the key didn't register. Flag me
> down — and meanwhile, go straight on to Part 4. You don't need this working to
> do the rest of the lab.

---

## Part 4 — Branches and your first merge conflict (14 minutes) · no account needed

A **branch** is a movable label pointing at a commit. That's genuinely all it
is, and it's why branches in git are cheap and fast.

### 4.1 Make a branch and commit on it

```
git switch -c add-history-question
```

Open `questions.py` and add a question **directly below** the line reading
`# --- ADD YOUR QUESTIONS BELOW THIS LINE ---`. Mind the indentation — four
spaces, matching the questions above it:

```
    {"prompt": "In what year was the Rosetta Stone discovered?",
     "answer": "1799"},
```

```
git add questions.py
git commit -m "Add a history question"
```

### 4.2 Make a second branch from main

```
git switch main
```

Look at `questions.py`. Your history question is **gone** — because it lives on
the other branch. That's not a bug; it's the entire point of branching. Switch
back and forth a couple of times and watch the file change.

Now branch again, from `main`:

```
git switch -c add-science-question
```

Add a *different* question in the *same place*, right below that marker line:

```
    {"prompt": "What is the chemical symbol for potassium?",
     "answer": "K"},
```

```
git add questions.py
git commit -m "Add a science question"
```

### 4.3 Merge the first branch

```
git switch main
git merge add-history-question
```

Git says **`Fast-forward`**. Because `main` hadn't moved since you branched,
there was nothing to reconcile — git just slid the `main` label forward.

### 4.4 Merge the second — and hit the conflict

```
git merge add-science-question
```

```
CONFLICT (content): Merge conflict in questions.py
Automatic merge failed; fix conflicts and then commit the result.
```

**Don't panic, and don't delete anything.** Both branches added a line in the
same spot, so git genuinely cannot know what you meant. It's asking you a
question, not reporting a failure.

```
git status
```

Notice git tells you exactly what to do next. Open `questions.py`:

```
<<<<<<< HEAD
    {"prompt": "In what year was the Rosetta Stone discovered?",
     "answer": "1799"},
=======
    {"prompt": "What is the chemical symbol for potassium?",
     "answer": "K"},
>>>>>>> add-science-question
```

- Between `<<<<<<< HEAD` and `=======` is **what's on the branch you're on**.
- Between `=======` and `>>>>>>>` is **what's on the branch you're merging in**.

Resolving means editing the file until it says what you want, then deleting all
three marker lines. Here the right answer is **keep both questions** — they don't
conflict in any meaningful sense, they just landed on the same line number.

> 🔑 The most important idea in this lab: resolving a conflict is **not** "pick
> side A or side B." It's "write the correct code." Sometimes that's one side,
> sometimes both, sometimes something neither branch had.

Edit until it reads:

```
    {"prompt": "In what year was the Rosetta Stone discovered?",
     "answer": "1799"},
    {"prompt": "What is the chemical symbol for potassium?",
     "answer": "K"},
```

**Verify before you commit** — a resolved conflict is just code you edited by
hand, and it's easy to leave a stray `=======` behind:

```
python quiz.py --demo
```

If that runs without a syntax error and asks five questions, you got it right:

```
git add questions.py
git commit --no-edit
git log --oneline --graph --all
```

✅ **Checkpoint:** you can see the two branches diverge and come back together at
a merge commit.

### 4.5 Clean up

Merged branches are clutter. Delete them — the commits are safely on `main`:

```
git branch -d add-history-question
git branch -d add-science-question
git branch
```

> `-d` refuses to delete a branch whose work isn't merged. That's a safety
> feature. (`-D` forces it — reach for that only when you mean it.)

---

## Part 5 — Publish your work (4 minutes) · needs your account + SSH key

Everything you've done is on your laptop only. Let's put it on GitHub — which
also proves your SSH key works.

**Fork the repo:** open the course repo on GitHub and click the green **Fork**
button, then **Create fork**. You now have your own copy at
`https://github.com/YOUR-USERNAME/study-buddy`.

Your clone still points at the course copy, which you can't write to. Look:

```
git remote -v
```

`origin` is just a nickname for a URL, and you can repoint it. On your fork's
page, click the green **Code** button → **SSH** tab → copy the URL starting
`git@github.com:`. Then:

```
git remote set-url origin git@github.com:YOUR-USERNAME/study-buddy.git
git remote -v
git push -u origin main
```

✅ **Checkpoint:** refresh your fork on GitHub. You should see your `.gitignore`
commit, your revert, and your merge — all of today's work.

> Didn't work? If you got `Permission denied (publickey)`, your SSH key isn't
> registered — see 3.4. If it asks for a username and password, you used the
> HTTPS URL instead of the SSH one; run `git remote set-url` again with the SSH
> URL. **Neither costs you any of today's learning** — all of that is already
> committed safely on your laptop.

---

## Reference

### The command to run constantly

```
git status
```

It tells you what branch you're on, what's changed, what's staged, and — when
you're mid-conflict — exactly what to do next. Read it. It's written for you.

### Today's commands

| Goal | Command |
|---|---|
| What's going on? | `git status` |
| See history | `git log --oneline --graph --all` |
| See one commit | `git show <hash>` |
| Find the commit that touched some code | `git log -S "some code"` |
| See unstaged changes | `git diff` |
| See staged changes | `git diff --staged` |
| Unstage a file | `git restore --staged <file>` |
| Discard uncommitted changes ⚠️ | `git restore <file>` |
| Fix the last commit message (unpushed) | `git commit --amend` |
| Undo an old commit safely | `git revert <hash>` |
| New branch | `git switch -c <name>` |
| Switch branches | `git switch <name>` |
| Combine a branch in | `git merge <name>` |
| Delete a merged branch | `git branch -d <name>` |
| Where does origin point? | `git remote -v` |
| Send your work | `git push` |

### When something goes wrong

**"I edited a file and want my changes gone."**
`git restore <file>` — permanent, so be sure.

**"I staged something I didn't mean to."**
`git restore --staged <file>` — your edit is kept, just unstaged.

**"My last commit message is wrong."**
Not pushed? `git commit --amend`. Already pushed? Leave it.

**"A commit from a while back was a mistake."**
`git revert <hash>`.

**"I'm in a conflict and I want out."**
`git merge --abort` puts you back exactly where you were. Always safe.

**"My push was rejected."**
`git pull`, resolve any conflict, then `git push`.

**"`Permission denied (publickey)`."**
GitHub doesn't recognize your key. Re-do Part 3, and check you pasted the
**`.pub`** file.

**"I have no idea what state I'm in."**
`git status`, then `git log --oneline --graph --all`. Between those two you can
always work out where you are. And no committed work is ever really lost — if it
was committed, it can be recovered.
