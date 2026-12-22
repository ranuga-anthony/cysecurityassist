---
document_id: CYBER-LAB-000
title: Linux Command Line Fundamentals
category: linux
source: Cybersecurity Lab0(1).pdf
source_pages: 5
source_type: personal_lab_notes
processing: curated_markdown
corpus_version: v2
---

# Linux Command Line Fundamentals

## Directory navigation and command history

Source page: 1 (with navigation examples on pages 2–3).

- `ls` lists directory contents. In the lab, the working directory is `/home/kali`.
- `history` displays previously recorded shell commands.
- `cd` changes the current working directory; `cd` with no argument returns to the home directory.
- `pwd` prints the current working directory.

## Creating directories and files

Source page: 2.

`mkdir` creates a directory; `mkdir -p` creates missing parent directories as needed. The lab creates `labenv` and its nested `labtest0` directory. `touch` creates an empty file if it does not exist (it also updates timestamps on an existing file). `cat` displays file contents.

```bash
mkdir labenv
mkdir -p labenv/labtest0
cd labenv/labtest0
touch test.txt
cat test.txt
```

The newly created empty file produces no visible content when read with `cat`.

## Writing text and shell redirection

Source pages: 2–3.

`echo` writes text to standard output. The `>` redirection operator writes output to a file, replacing existing content; `>>` appends instead.

```bash
echo "hello world"
echo "hello world" > test.txt
echo "hello world twice" >> test.txt
cat test.txt
```

Expected file content:

```text
hello world
hello world twice
```

## Text editors, copying and moving files

Source page: 3.

The lab uses Mousepad, Vim and Nano as text editors. `cp` copies a source file to a destination; `mv` moves or renames a file.

```bash
mousepad test.txt
vim test.txt
nano test.txt
cp test.txt test2.txt
mv test2.txt /home/kali/
```

The copied file has the same contents as its source. Moving the copy to the home directory leaves the original in the lab directory.

## Pipes, searching and counting

Source page: 4 (terminal screenshot; selected commands interpreted).

The pipe `|` passes the output of one command into another command. `wc` counts lines, words and bytes by default. `grep` searches text for matching lines. The screenshot demonstrates these operations and a search of the local account information file.

```bash
echo "hello" | wc
grep "kali" /etc/passwd
```

`/etc/passwd` contains account metadata; it is not a file of plaintext passwords. The screenshot also shows `date` (system date/time), `head -n 1 test.txt` (first line of a file), and `man rm` (manual for `rm`).

## Privileges and removal

Source pages: 4–5 (terminal screenshots; selected commands interpreted).

The screenshot demonstrates switching to a privileged shell and exiting it. Administrative privileges should be used only when needed. `rm` removes a file, and `rm -r` removes a directory recursively, including its contents. These operations can destroy data; check paths first. The lab removes temporary test files and a test directory.

```bash
rm test2.txt
rm -r labtest1
```

Run removal examples only if those are disposable files or directories you created in the lab.
