# Auto Git Push

A Python script that automates git add, commit, and push in a single command, with auto-generated commit messages.

## What it does

1. Asks for a commit message (uses auto build_message function if I leave it empty)
2. Runs `git add .`
3. Runs `git commit`
4. Runs `git pull --rebase`
5. Runs `git push`
6. Stops and shows an error message if any step fails

## How to run it

1. Make sure the folder is a git repo connected to GitHub
2. Run:

    python3 auto_push.py

## What I learned

- using subprocess, writing a function, checking returncode

## Built with

- Python 3
- Git
