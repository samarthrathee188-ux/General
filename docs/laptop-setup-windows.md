# Laptop setup — Windows, step by step

Nothing here assumes you have used a terminal before. Do the steps in order.
Do not skip a restart: several steps only work after PowerShell is reopened.

**Two folders get created, and they are different things:**

| Folder | What it holds |
|---|---|
| `C:\Users\<you>\varnish-code` | the tools, from GitHub |
| `C:\Users\<you>\varnish` | your videos and working files |

---

## Step 1 — Open PowerShell

1. Press the **Windows key**.
2. Type `powershell`.
3. Click **Windows PowerShell**.

**Important:** if you see an entry ending in **(x86)**, do not use it. Claude
Code does not run on 32-bit PowerShell.

You should see a blue or black window with a line ending in `PS C:\Users\...>`.
That `PS` at the start matters — it means you are in PowerShell. Every command
below assumes it.

**How to paste:** right-click inside the window. That pastes. Then press
**Enter** to run.

---

## Step 2 — Install the three tools

Paste these **one at a time**, pressing Enter after each and waiting for it to
finish before pasting the next. Each may take a few minutes and may ask you to
approve something — say yes.

```powershell
winget install --id Git.Git -e --accept-package-agreements --accept-source-agreements
```

```powershell
winget install --id Python.Python.3.12 -e --accept-package-agreements --accept-source-agreements
```

```powershell
winget install --id Gyan.FFmpeg -e --accept-package-agreements --accept-source-agreements
```

**If a package ID is not found**, run `winget search git` (or `python`, or
`ffmpeg`) to see the real ID, or install from the website instead:
Git <https://git-scm.com/downloads/win> ·
Python <https://www.python.org/downloads/windows/> (tick **Add python.exe to
PATH** during install).

### Now close PowerShell completely and open it again

Newly installed programs are only visible to a **new** window. Click the X,
then repeat Step 1.

---

## Step 3 — Check all three worked

Paste each line, press Enter, and check you get a version number:

```powershell
git --version
```

```powershell
python --version
```

```powershell
ffmpeg -version
```

**What you want to see:** `git version 2.x`, `Python 3.12.x`, and a long
ffmpeg block whose first line starts `ffmpeg version`.

**If `python --version` opens the Microsoft Store instead:** Windows has a
placeholder in the way. Press Windows key → type `manage app execution
aliases` → open it → turn **off** both switches named **python.exe** and
**python3.exe**. Then close and reopen PowerShell and try again.

**If any command says "not recognized":** that tool did not install. Go back
to Step 2 for that one.

---

## Step 4 — Install Claude Code

```powershell
irm https://claude.ai/install.ps1 | iex
```

This prints nothing while it downloads. **Wait.** It can take a minute or two.

### Close PowerShell and open it again, then check:

```powershell
claude --version
```

You want a version number such as `2.1.211 (Claude Code)`.

**If it says `claude` is not recognized**, its folder is missing from your
PATH. Paste this, then close and reopen PowerShell and try again:

```powershell
$currentPath = [Environment]::GetEnvironmentVariable('PATH', 'User')
[Environment]::SetEnvironmentVariable('PATH', "$currentPath;$env:USERPROFILE\.local\bin", 'User')
```

---

## Step 5 — Download the toolkit

```powershell
cd $HOME
```

```powershell
git clone https://github.com/samarthrathee188-ux/General.git varnish-code
```

**A browser window will open asking you to sign in to GitHub.** Sign in with
the account that owns the repository. The repository is private, so this will
not work without signing in.

```powershell
cd varnish-code
```

```powershell
git checkout ccr-daaf9999-1k5x5z
```

**This line is not optional.** Everything built for Varnish lives on that
branch. The default branch is empty.

Check it worked:

```powershell
git log --oneline -1
```

You should see a line mentioning a Windows setup script. If instead you see
`Initial commit`, the checkout did not happen — run the `git checkout` line
again and read the error.

---

## Step 6 — Run the setup script

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

That allows scripts **for this window only**. It resets when you close it.

```powershell
.\setup-windows.ps1
```

This takes about ten minutes. It installs the Python packages, downloads the
narration voice (about 63 MB), creates your working folders, runs the tests,
and makes a voice sample.

**Watch for `OK` in green.** At the end it prints either *Setup complete* or a
list of problems.

**If it stops with an error:** copy the whole red block and send it to me. Do
not try to work around it.

**If it tells you ffmpeg was just installed and to re-run:** close PowerShell,
open it again, `cd $HOME\varnish-code`, and repeat Step 6.

---

## Step 7 — Listen to the voice

Open File Explorer and go to:

```
C:\Users\<you>\varnish\voice-test.wav
```

Double-click it. **Use headphones.**

This is the decision, and nobody can make it for you: **does that voice hold
your attention for twelve minutes?**

- **Yes** → you are done. The whole stack costs nothing.
- **No** → budget about £22/month for ElevenLabs Creator before video one.

---

## Step 8 — Start Claude Code in the folder

```powershell
cd $HOME\varnish-code
```

```powershell
claude
```

The first time, it opens a browser to sign in. Claude Code needs a paid plan
(Pro, Max, Team or Console) — the free plan does not include it.

Once it is running, type this and press Enter:

```
Read docs/varnish-checklist.md and docs/varnish-launch.md. I have finished
phases 0 to 4. Set up the folder for video one: The Diamond Crash Nobody in
the Trade Will Talk About.
```

From then on you are talking to Claude on your own machine, and it can create
files, run commands and edit scripts directly.

**Useful while you are in there:** `/help` lists commands, **Esc** interrupts,
`exit` quits. You cannot click in the window — use the arrow keys.

---

## When something goes wrong

| Message | Meaning | Fix |
|---|---|---|
| `The token '&&' is not a valid statement separator` | You are in PowerShell but pasted a Command Prompt command | Use the PowerShell version |
| `'irm' is not recognized` | You are in Command Prompt, not PowerShell | Close it, open **Windows PowerShell** |
| `running scripts is disabled on this system` | Execution policy | Run the `Set-ExecutionPolicy` line from Step 6 |
| `claude` not recognized | PATH | The PATH fix in Step 4 |
| `python` opens the Store | Windows placeholder app | App execution aliases, Step 3 |
| Clone asks for a password and fails | GitHub needs browser sign-in | Make sure Git for Windows installed — it brings the sign-in helper |

---

## What done looks like

- [ ] `git --version`, `python --version`, `ffmpeg -version` all answer
- [ ] `claude --version` answers
- [ ] `C:\Users\<you>\varnish-code` exists and `git log --oneline -1` mentions the setup script
- [ ] `setup-windows.ps1` finished with **Setup complete**
- [ ] `C:\Users\<you>\varnish\voice-test.wav` plays
- [ ] You have decided about the voice
- [ ] `claude` starts inside `varnish-code`

Then tick **"Decide where project files live on the laptop"** on the
checklist — the answer is `C:\Users\<you>\varnish` — and phase 4 is done.

---

Install commands verified against code.claude.com/docs on 15 Dec 2026.
The winget package IDs for Git and Python were not verified from this
machine; if one is rejected, use `winget search` or the website links in
Step 2.
