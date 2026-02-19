import hashlib
import sys

expected = sys.argv[2]

sha256 = hashlib.sha256()
with open(sys.argv[1], "rb") as f:
    for chunk in iter(lambda: f.read(8192), b""):
        sha256.update(chunk)

print(sha256.hexdigest() == expected)
