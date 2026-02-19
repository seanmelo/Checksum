# Checksum

Lightweight Python utility to verify the sha256 hash of a file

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
