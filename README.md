# Auto Git Push

A Python script that stages, commits, and pushes my changes to GitHub with one command.

## What it does

1. Asks for a commit message (uses "Update" if I leave it empty)
2. Runs `git add .`
3. Runs `git commit`
4. Runs `git push`
5. Stops and shows an error message if any step fails

## How to run it

1. Make sure the folder is a git repo connected to GitHub
2. Run:

    python3 auto_push.py

## What I learned

- using subprocess, writing a function, checking returncode

## Built with

- Python 3
- Git
