# Linux and the shell

> Linux gives you many small programs that read and write streams of text. The shell is the language that connects them, so a one-line command can replace a page of code.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L2 | 30 minutes | No prerequisite | [FND104](../../01_year_1_foundations/semester_1/FND104_the_developers_toolkit_linux_shell_git/README.md), [OPS302](../../03_majors/devops_sre_platform_engineering/year_3/OPS302_linux_systems_administration_in_depth/README.md) |

## What it is and why it exists

A web server is failing. Its log has two million lines. Which page fails most often? No window with buttons was built for that question. In a shell, you type one line and have the answer in seconds.

The **kernel** is the core of the operating system: it controls hardware, memory and processes (see [Operating systems](../03_cs_core/operating_systems.md)). The **shell** is an ordinary program that reads your commands and asks the kernel to run them. **Bash** is the most common one on Linux servers.

Linux comes from the Unix tradition, and two of its ideas explain most of what follows:

- **Many things look like files.** Documents, devices, network connections and even information about the running system can be read and written in the same way.
- **Programs should do one job and combine well.** Each reads text in and writes text out, so the output of one can feed the next.

You meet Linux on almost every server, inside every Linux container and in most build pipelines.

## How it works

### Files and streams

The whole file system is one tree starting at `/`. Configuration lives mostly in `/etc`, logs in `/var/log`, your files in `/home/<name>`. `/proc` is not on any disk: the kernel creates it to show live information, such as a folder for every running process.

Each process starts with three open streams, numbered by **file descriptors**:

```mermaid
flowchart LR
    K["keyboard or file"] -->|"stdin (0)"| A["program A"]
    A -->|"stdout (1)"| P["pipe"]
    P -->|"stdin (0)"| B["program B"]
    B -->|"stdout (1)"| O["screen or file"]
    A -->|"stderr (2)"| E["screen"]
    B -->|"stderr (2)"| E
```

A **pipe** (`|`) sends one program's output into the next one's input. Errors travel on a separate stream, so they do not get mixed into the data.

```bash
ls > files.txt              # output to a file, replacing it
ls >> files.txt             # append
make 2> errors.txt          # only the errors
make > all.txt 2>&1         # both: order matters, redirect stdout first
```

The two programs in a pipe run at the same time. When the pipe between them fills up, the writer waits, so you can process a huge file in little memory.

### Finding and shaping text

| Tool | Job | Example |
|---|---|---|
| `grep` | Keep lines that match a pattern | `grep -rn "timeout" src/` |
| `find` | Find files by name, age, size | `find . -name '*.log' -mtime +7` |
| `sed` | Edit a stream line by line | `sed 's/http:/https:/g' links.txt` |
| `awk` | Work with columns, filter and total | `awk '$4 == 500 {print $3}' access.log` |
| `sort`, `uniq -c` | Order lines, count repeats | `sort \| uniq -c \| sort -rn` |
| `head`, `tail -f` | See the start, follow the end | `tail -f app.log` |

Here is a tiny log with columns for address, method, path and status, and the question from the start.

```text
$ head -3 access.log
10.0.0.1 GET /home 200
10.0.0.2 GET /cart 500
10.0.0.1 GET /cart 500
$ awk '$4 == 500 {print $3}' access.log | sort | uniq -c | sort -rn
      3 /cart
      1 /pay
```

Read it left to right: keep the path of each line with status 500, sort so that equal paths sit together, count each group, then put the biggest first. `uniq` only merges **neighbouring** lines, which is why the first `sort` is there.

Quote patterns (`'*.log'`), or the shell expands the `*` before `find` ever sees it.

### Permissions

`ls -l` shows something like `-rwxr-x---`. After the type come three groups: **owner**, **group** and **others**, each with read, write and execute.

| Bit | On a file | On a folder |
|---|---|---|
| r (4) | Read the content | List the names |
| w (2) | Change the content | Create, delete and rename entries (with x) |
| x (1) | Run it | Pass through it to reach what is inside |

Add the numbers per group: `chmod 640 notes.txt` gives the owner read and write, the group read, others nothing. Deleting a file depends on the permissions of its **folder**, not of the file. `sudo` runs one command as the administrator. Users, groups and services are covered in [Linux administration](../05_cloud_and_operations/linux_administration.md).

### Processes and signals

A **process** is a running program with an ID (PID). `ps aux` lists processes and `top` shows the busy ones. A trailing `&` runs a command in the background.

A **signal** is a short message to a process.

| Signal | Sent by | Can the program handle it? |
|---|---|---|
| `SIGINT` | Ctrl+C | Yes |
| `SIGTERM` | `kill <pid>`, service managers | Yes: the polite request to stop |
| `SIGHUP` | Terminal closing; many servers treat it as "reload" | Yes |
| `SIGKILL` | `kill -9 <pid>` | No: the process is destroyed at once |

```mermaid
sequenceDiagram
    participant M as service manager
    participant A as your application
    M->>A: SIGTERM
    A->>A: stop taking new requests
    A->>A: finish current work, save, close
    A-->>M: exit
    Note over M,A: if it is still running after a time limit
    M->>A: SIGKILL
```

Handle `SIGTERM` in your services, or every deployment may cut requests off halfway. Use `kill -9` last, because the program gets no chance to clean up.

### SSH

**SSH** gives you an encrypted shell on another machine. Use a **key pair** instead of a password: `ssh-keygen -t ed25519` creates a private key, which stays with you, and a public key, which goes in `~/.ssh/authorized_keys` on the server. Protect the private key with a passphrase.

On the first connection SSH shows the server's **fingerprint** and remembers it in `known_hosts`. If it later changes, SSH warns loudly. Find out why before continuing.

```bash
ssh asha@server.example.com
scp report.csv asha@server.example.com:/tmp/
ssh -L 5432:localhost:5432 asha@server.example.com   # reach the server's database from your laptop
```

## Worked example

**What a pipeline really does.** Each stage takes lines and passes lines on, one at a time. Python generators behave the same way, so the log question can be rebuilt in a few functions.

```python
from collections import Counter

LOG = """10.0.0.1 GET /home 200
10.0.0.2 GET /cart 500
10.0.0.1 GET /cart 500
10.0.0.3 POST /pay 200
10.0.0.2 GET /cart 500
10.0.0.1 GET /pay 500"""

def lines(text):                      # cat
    yield from text.splitlines()

def only_status(rows, status):        # awk '$4 == 500 {print $3}'
    for row in rows:
        ip, method, path, code = row.split()
        if code == status:
            yield path

def count_sorted(items):              # sort | uniq -c | sort -rn
    return Counter(items).most_common()

for path, n in count_sorted(only_status(lines(LOG), "500")):
    print(f"{n:7d} {path}")
```

Output:

```text
      3 /cart
      1 /pay
```

`only_status` never holds the whole log. Counting must remember one entry per different path, and real `sort` must see all its input before it can write the first line, spilling to disk if needed.

**A script that fails safely.** A shell script keeps going after an error unless told otherwise, and that is how a backup script deletes the old copy after failing to make the new one.

```bash
#!/usr/bin/env bash
set -euo pipefail

src=${1:?usage: backup.sh FOLDER}
out="backup-$(date +%F).tar.gz"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT       # runs on success and on failure

tar -czf "$work/archive" -C "$src" .
mv -- "$work/archive" "$out"
echo "wrote $out"
```

- `-e` stops at a failing command. `-u` stops at an unset variable, so a typo cannot turn `"$dir/"` into `/`. `pipefail` makes a pipeline fail if any stage fails.
- `-e` has exceptions: it does not stop for a command tested by `if` or `while`, or for most parts of a `&&` or `||` chain. Still check important results yourself.
- `--` ends the options, so a file name starting with `-` is not read as a flag.

**Quote your variables.** Without quotes, the shell splits a value at spaces.

```text
$ name="my report.txt"
$ printf '[%s]\n' $name
[my]
[report.txt]
$ printf '[%s]\n' "$name"
[my report.txt]
```

## Where it is used

- **Servers and containers.** A `Dockerfile` `RUN` line is a shell command. See [Docker and containers](../05_cloud_and_operations/docker_and_containers.md).
- **CI pipelines.** Build and deploy steps are mostly shell. See [CI/CD](../05_cloud_and_operations/ci_cd.md).
- **Incident work.** Searching logs, checking which process holds a port, watching a disk fill up.
- **Daily development.** Git hooks, project scripts, renaming hundreds of files, joining tools that were never designed to meet.

## Choices and trade-offs

| Use | When | Move on when |
|---|---|---|
| A one-line pipeline | A question you ask once | You have to reread it to understand it |
| A Bash script | Gluing programs together, simple steps | It needs data structures, maths or careful error handling |
| Python or another language | Logic, parsing JSON, tests | It is only calling three commands |

Google's shell style guide suggests another language once a script passes about 100 lines or its control flow stops being simple. For structured data, use a real parser such as `jq` for JSON instead of `grep`.

Scripts also meet different systems. Tools with the same name, such as `sed` and `date`, can take different options on different systems, so test a script where it will run. `/bin/sh` may not be Bash, so start Bash scripts with a Bash line.

## Common mistakes

1. **Unquoted variables**, especially next to `rm`.
2. **Running commands you copied without reading them**, above all with `sudo` or `curl ... | bash`.
3. **`chmod 777` to make an error go away.** It lets every user change the file. Find which user needs what.
4. **Redirecting into the file you are reading.** `sort data > data` empties the file before `sort` reads it. Use `sort -o data data`.
5. **Parsing the output of `ls`.** File names can contain spaces and newlines. Use a glob or `find`.
6. **Assuming the working folder.** A script started by a scheduler runs somewhere else, with a much smaller `PATH`.

## What strong engineers know

- **Exit status is the contract.** Zero means success. `&&`, `||`, `if` and CI systems all rely on it, so your own programs must return non-zero when they fail.
- **Make destructive scripts show their plan.** A dry-run mode that prints what would change, checks on required variables and safety against running twice prevent the worst accidents.
- **A full disk or a lost process often hides in an open file.** A deleted file that a process still holds open keeps using space. `lsof` or `/proc/<pid>/fd` shows it.
- **Learn to ask the system before guessing.** `man`, `--help`, `type cmd`, `ss -lntp` and `ps` answer most "why is this happening" questions in under a minute.
- **A process needs a supervisor, not a terminal.** `nohup` and `&` are for quick jobs. Anything that must survive reboots and crashes belongs to systemd or a container platform.

## Practice

1. **Interrogate a log (30 min).** Take any log file and find the five most common lines of one kind with a single pipeline. *Done when* you can explain every stage and what breaks if you remove it.
2. **Harden a script (1 hour).** Write a script that renames all `.jpeg` files to `.jpg`, with a `--dry-run` option. *Done when* it works on names with spaces, never overwrites a file, and `shellcheck` reports nothing.
3. **Stop gracefully (1 hour).** Write a Python program that loops, catches `SIGTERM`, finishes the current step and exits with status 0. Run it on Linux and send `kill`. *Done when* the last step is always complete.

## Check yourself

<details><summary>1. Why does `sort | uniq -c` need the `sort`?</summary>

`uniq` compares only neighbouring lines. Without sorting, equal lines that are apart are counted separately.
</details>

<details><summary>2. You can read a file but cannot open it through its full path. What might be missing?</summary>

Execute (search) permission on one of the folders along the path.
</details>

<details><summary>3. What is the difference between `kill 4211` and `kill -9 4211`?</summary>

The first sends `SIGTERM`, which the program can catch to clean up. The second sends `SIGKILL`, which it cannot catch.
</details>

<details><summary>4. A script uses `set -e`, and `false | true` does not stop it. Why?</summary>

A pipeline reports the status of its last command unless `pipefail` is set.
</details>

<details><summary>5. SSH says the host key has changed. What should you do?</summary>

Do not just delete the old entry. Check whether the server was rebuilt or moved, through another trusted channel. If nobody can explain it, someone may be intercepting the connection.
</details>

## Watch and read

- [The Unix Chainsaw](https://www.youtube.com/watch?v=sCZJblyT_XM), Gary Bernhardt. Live examples of composing small tools into powerful ones.
- [What UNIX Cost Us](https://www.youtube.com/watch?v=9-IWMbJXoLM), Benno Rice, linux.conf.au 2020. A useful critical view of the tradition.
- [Google shell style guide](https://google.github.io/styleguide/shellguide.html). Short and practical.
- [OverTheWire: Bandit](https://overthewire.org/wargames/bandit/). A legal practice game that teaches the command line.

## Sources

Checked December 2026.

- [pipe(7)](https://man7.org/linux/man-pages/man7/pipe.7.html), Linux manual
- [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html)
- [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html) (how permissions are checked)
- [proc(5)](https://man7.org/linux/man-pages/man5/proc.5.html)
- [ssh(1)](https://man7.org/linux/man-pages/man1/ssh.1.html)
- [Bash manual: the set builtin](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html)
- [Google shell style guide](https://google.github.io/styleguide/shellguide.html)

_Last reviewed: 2026-12_
