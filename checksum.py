import hashlib
import sys

filename = sys.argv[1]
expected = sys.argv[2]

sha256 = hashlib.sha256()
with open(sys.argv[1], "rb") as file:
    for chunk in iter(lambda: file.read(4194304), b""):
        sha256.update(chunk)

if sha256.hexdigest() == expected:
    print(f"Match: {filename}")
else:
    print(f"No match: {filename}")
