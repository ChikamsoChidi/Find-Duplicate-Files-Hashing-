# Duplicate File Finder

A Python-based utility that crawls through directories to identify duplicate files based on their data content rather than just filenames.

## Core Features

### 1. Data-Centric Identification
Filenames can be misleading. This tool uses **cryptographic hashing** to ensure that files are only flagged as duplicates if their actual contents match. 

### 2. Optimized Hashing with MD5
The tool utilizes the `hashlib` library to generate MD5 hashes. While SHA-256 is often used for high-security applications like SSL and cryptocurrency, MD5 was chosen here for its superior speed. 
* To further optimize performance, the script only hashes a 300KB sample of larger files, allowing it to process large directories quickly.

### 3. Recursive Directory Traversal
The script uses recursion to navigate the file system. This allows the tool to tunnel through infinite layers of subfolders automatically, ensuring that no file is missed regardless of how deep it is buried in the directory tree.

### 4. Efficient Data Mapping
The tool stores results in a Python dictionary. By using the hash as a key and file paths as values, it provides a highly efficient way to group and identify duplicates.

## How It Works

1. **Input:** The user provides a starting directory path.
2. **Traversal:** The script recursively enters every folder and subfolder.
3. **Hashing:** It generates a digital fingerprint for each file.
4. **Comparison:** If a fingerprint already exists in the dictionary, the file is flagged as a duplicate.
5. **Output:** A list of all identified duplicate groups is displayed.

## Technical Choices

* **Language:** Python
* **Library:** `hashlib` (for hashing) and `os` (for file system navigation)
* **Strategy:** MD5 Hashing + Partial Hashing for large files + Recursive Traversal
