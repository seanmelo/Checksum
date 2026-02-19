# Checksum

Lightweight Python utility to verify the sha256 hash of a file

Running a checksum on a Linux distribution ISO isn't difficult,
but it's not something anyone wants to do.
This script automates the checksum process to where you only
need your filename and the sha256 hash value from the developer.

## Usage

```bash
python3 checksum.py <filename> <target_hash_value>
```

## Example Output

```bash
python3 checksum.py alpine-standard-3.23.3-aarch64.iso e0d4f53d2a4aae11bc5500d4ae20683f6d1ad1360769e031c2353a5bf0653bc8
```

> Match: alpine-standard-3.23.3-aarch64.iso

```bash
python3 checksum.py my_cool_python_script.py "I use arch btw"
```

> No Match: my_cool_python_script.py
