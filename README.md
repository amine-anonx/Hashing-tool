# Hash Tools

A simple Python tool for basic hash operations including comparison, identification, generation, and basic MD5 cracking.

---

## Features

* Hash comparison
* Hash length detection
* Hash type identification
* MD5 hash generation
* MD5 hash cracking using a wordlist

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/Hashing-tool.git
cd Hashing-tool
```
## Requirements

* Python 3.x
* `hashlib`
* `termcolor`

Install the required dependency:

```bash
pip install termcolor
```

---

## Usage

Run the tool:

```bash
python3 Hashing.py
```

You will be presented with the following menu:

```text
Hash Comparison [1]
Hash Length [2]
Hash Type Detection [3]
MD5 Hashing [4]
MD5 Cracking [5]
```

---

## Available Functions

### 1. Hash Comparison

Compare two hashes and verify whether they match.

**Example**

```text
Enter the hash[1]: 5f4dcc3b5aa765d61d8327deb882cf99
Enter the hash[2]: 5f4dcc3b5aa765d61d8327deb882cf99

[+] Matched
```

---

### 2. Hash Length

Determine the length of a given hash.

**Example**

```text
Enter the hash:
5f4dcc3b5aa765d61d8327deb882cf99

The hash length is: 32
```

---

### 3. Hash Type Detection

Identify common hash types based on hash length.

Supported hash types:

| Hash Type | Length |
| --------- | ------ |
| MD5       | 32     |
| SHA1      | 40     |
| SHA224    | 56     |
| SHA256    | 64     |
| SHA384    | 96     |
| SHA512    | 128    |

---

### 4. MD5 Hashing

Generate an MD5 hash from plain text.

**Example**

```text
Enter your text:
password123

The result is:
482c811da5d5b4bc6d497ffa98491e38
```

---

### 5. MD5 Cracking

Attempt to crack an MD5 hash using a wordlist.

**Example**

```text
Enter the hash:
5f4dcc3b5aa765d61d8327deb882cf99

Enter the wordlist Name/Path:
rockyou.txt

[+] Password Found: password
```

---



