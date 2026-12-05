import subprocess
statusResult = subprocess.run(
    ["git", "status", "--short" ],
    capture_output=True,
    text=True
    )

results = statusResult.stdout.splitlines()

clean = []
for result in results:
    clean.append(result[3:])

print(clean)

if len(clean) == 0:
    print("Nothing to commit")
else:
    word = "file: " if len(clean) == 1 else "files: "
    message = "Update " + str(len(clean)) + " " + word + ", ".join(clean)
    print(message)
#python3 auto_add_commit_title.py