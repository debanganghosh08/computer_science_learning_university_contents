# Virtual memory and file systems

> Two illusions the kernel keeps up: every program has a large private memory, and a disk is a tree of named files.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Operating systems](operating_systems.md), [The memory hierarchy](../01_history_and_hardware/memory_hierarchy.md) | [CS203](../../02_year_2_core_computer_science/semester_3/CS203_operating_systems/README.md) |

## What it is and why it exists

Two programs both store a value at address `0x7f3a2b4c5d6e`. They do not overwrite each other, because the address is not a real location in RAM. It is a **virtual address**. The CPU translates it to a **physical address** using a map that belongs to the running process.

This gives isolation, since a process cannot name memory that is not in its map. It gives freedom, since physical memory can be scattered, shared or moved. And it gives overcommitment, since programs may ask for more memory than they ever touch.

A **file system** does a similar job for storage. A drive offers numbered blocks. The file system turns them into names, folders, permissions and sizes, and tries to keep that structure correct when the power fails.

## How it works

### Pages and page tables

Memory is managed in fixed chunks called **pages**, commonly 4 KiB. The physical chunk that holds a page is a **frame**. A **page table** records, for each virtual page, which frame it is in and what is allowed: read, write, execute.

One flat table for a 48-bit address space would be huge, so the table is a tree. On x86-64 with four levels, each level uses 9 bits of the address and the last 12 bits are the position inside the page:

```python
PAGE_BITS = 12                      # 4 KiB pages
INDEX_BITS = 9                      # 512 entries per table
LEVELS = 4                          # 4 x 9 + 12 = 48-bit virtual address

def split(address):
    offset = address & ((1 << PAGE_BITS) - 1)
    indexes = []
    for level in range(LEVELS - 1, -1, -1):
        shift = PAGE_BITS + level * INDEX_BITS
        indexes.append((address >> shift) & ((1 << INDEX_BITS) - 1))
    return indexes, offset

for address in (0x00007F3A2B4C5D6E, 0x00007F3A2B4C6D6E):
    indexes, offset = split(address)
    print(f"{address:#014x} -> table indexes {indexes}, offset {offset:#05x}")
```

Output:

```text
0x7f3a2b4c5d6e -> table indexes [254, 232, 346, 197], offset 0xd6e
0x7f3a2b4c6d6e -> table indexes [254, 232, 346, 198], offset 0xd6e
```

Addresses 4 KiB apart share the upper levels and differ only in the last index. Branches that are never used are never built. Some newer servers use five levels, giving 57-bit addresses.

Walking four levels on every memory access would be far too slow, so the CPU caches recent translations in the **TLB** (translation lookaside buffer).

### Page faults

When a translation is missing or not allowed, the CPU raises a **page fault** and the kernel decides what it means.

```mermaid
flowchart TD
    A["Program touches an address"] --> T{"In the TLB?"}
    T -->|"yes"| OK["Access memory"]
    T -->|"no"| W["Hardware walks the page table"]
    W --> V{"Entry present and allowed?"}
    V -->|"yes"| F["Fill the TLB"] --> OK
    V -->|"no"| K["Page fault: kernel takes over"]
    K --> R{"Is this a valid part of the process?"}
    R -->|"no"| S["Signal the process: segmentation fault"]
    R -->|"yes, data must be read"| Disk["Read from file or swap, then retry"]
    R -->|"yes, no disk read needed"| Z["Give a zero page or copy a shared one, then retry"]
```

A fault is normally not an error. It is how the kernel does work only when needed:

- **Demand paging:** starting a program maps its file but loads pages only when they are touched.
- **Copy on write:** after `fork`, parent and child share the same frames, marked read-only. The first write faults, and the kernel copies that one page.
- **Swap:** when RAM is short, the kernel moves rarely used pages to disk and reads them back on a fault. A machine that does this constantly is **thrashing**.

On a fault that needs disk, the thread sleeps. On one that does not, the cost is far smaller. Tools call these **major** and **minor** faults.

### The page cache and `mmap`

Linux keeps recently used file data in otherwise free RAM. This is the **page cache**. A `read` copies from it. A `write` usually just updates it and returns, and the kernel writes to disk later. So "free memory" on a healthy server is often small, and that is fine.

`mmap` maps a file into the address space, so reading the file becomes reading memory:

```python
import mmap
import tempfile

with tempfile.TemporaryFile() as f:
    f.write(b"hello, file\n" * 3)
    f.flush()
    with mmap.mmap(f.fileno(), 0) as view:       # the file appears as memory
        print(view[:5])
        view[:5] = b"HELLO"                      # assigning to memory changes the file
    f.seek(0)
    print(f.readline())
```

Output:

```text
b'hello'
b'HELLO, file\n'
```

### Inside a file system

In Unix-style file systems, each file has an **inode**: a record with the size, owner, permissions, times and the location of the data blocks. The inode does not hold the name. A **directory** is a list of name to inode number pairs. So one file can have two names (hard links), and renaming within a file system moves no data.

Creating a file changes several structures. A crash in the middle could leave them disagreeing. A **journal** fixes this: first write the intended changes to a log, then a commit record, then apply them in place. After a crash, finish committed entries and ignore the rest.

Linux's ext4 journals metadata only by default (`data=ordered`), writing file data before the metadata that points to it. It can also journal data, which is safer and slower. **Copy-on-write file systems** such as ZFS and Btrfs take another route: never overwrite live data, write new blocks, then switch a pointer.

## Worked example

**Which page should be evicted?** When memory is full, the kernel must choose. Three classic rules:

- **FIFO:** evict the page that arrived first.
- **LRU:** evict the page unused for longest.
- **Clock:** a cheap LRU approximation. Each page has an "accessed" bit, and a pointer circles, skipping and clearing marked pages.

```python
def fifo(pages, frames):
    memory, faults = [], 0
    for p in pages:
        if p not in memory:
            faults += 1
            if len(memory) == frames:
                memory.pop(0)                  # evict the oldest arrival
            memory.append(p)
    return faults

def lru(pages, frames):
    memory, faults = [], 0
    for p in pages:
        if p in memory:
            memory.remove(p)                   # will be re-added as most recent
        else:
            faults += 1
            if len(memory) == frames:
                memory.pop(0)                  # evict the least recently used
        memory.append(p)
    return faults

def clock(pages, frames):
    memory, used, hand, faults = [None] * frames, [0] * frames, 0, 0
    for p in pages:
        if p in memory:
            used[memory.index(p)] = 1          # hardware sets an "accessed" bit
            continue
        faults += 1
        while used[hand]:                      # second chance: clear the bit, move on
            used[hand] = 0
            hand = (hand + 1) % frames
        memory[hand], used[hand] = p, 1
        hand = (hand + 1) % frames
    return faults

belady = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
loop = [1, 2, 3, 4, 5] * 4                     # a scan slightly bigger than memory

print("pattern  frames  FIFO  LRU  Clock")
for name, pages in (("mixed", belady), ("loop", loop)):
    for frames in (3, 4):
        print(f"{name:7}  {frames:6}  {fifo(pages, frames):4}  {lru(pages, frames):3}  {clock(pages, frames):5}")
```

Output:

```text
pattern  frames  FIFO  LRU  Clock
mixed         3     9   10      9
mixed         4    10    8     10
loop          3    20   20     20
loop          4    20   20     20
```

Two surprises. FIFO got **worse** with more memory (9 faults, then 10), known as Belady's anomaly. And on a repeating scan slightly larger than memory, every rule missed every time, because each throws pages out shortly before they are needed again. This is why real caches try to detect scans.

**Saving a file so a crash cannot destroy it.** Overwriting in place can leave half a file. Write a new file, force it to disk, then rename it over the old one. On Linux, `rename` replaces the target atomically.

```python
import os
import tempfile

def atomic_write(path, data):
    folder = os.path.dirname(path) or "."
    fd, temp = tempfile.mkstemp(dir=folder)      # same file system as the target
    with os.fdopen(fd, "wb") as f:
        f.write(data)
        f.flush()                                # Python's buffer -> kernel page cache
        os.fsync(f.fileno())                     # page cache -> storage device
    os.replace(temp, path)                       # swap the name in one step
    if os.name == "posix":                       # make the new name durable too
        d = os.open(folder, os.O_RDONLY)
        os.fsync(d)
        os.close(d)

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "settings.json")
    atomic_write(path, b'{"theme": "light"}')
    atomic_write(path, b'{"theme": "dark"}')
    with open(path, "rb") as f:
        print(f.read().decode())
    print("files left in folder:", os.listdir(folder))
```

Output:

```text
{"theme": "dark"}
files left in folder: ['settings.json']
```

## Where it is used

- **Databases** depend on `fsync` to keep committed data. Some use the page cache, others bypass it and manage their own buffers. See [Transactions and storage engines](transactions_and_storage_engines.md).
- **Containers** use overlay file systems, which stack read-only image layers under one writable layer. See [Docker and containers](../05_cloud_and_operations/docker_and_containers.md).
- **Shared libraries** are loaded once into physical memory and mapped into many processes.
- **Model serving** often maps large weight files with `mmap`, so pages load on demand and can be shared between processes.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Buffered `write` without `fsync` | Fast, fine for caches and temporary files | Recent data lost on power failure |
| `fsync` after each change | Durability you can promise | Waits for the device every time |
| Batch many changes, then one `fsync` | High throughput with durability | Each change waits for the batch |
| `mmap` | Simple access, no extra copy | Errors arrive as signals, and stalls are hidden inside memory reads |
| Huge pages (2 MiB on x86-64) | Fewer TLB misses and faults | Wasted memory, occasional stalls to assemble them |

## Common mistakes

1. **Reading "virtual size" as memory used.** A process may reserve gigabytes and touch little. Look at resident memory, and remember shared pages are counted in each process.
2. **Assuming `write` or `close` means saved.** The data may still be only in RAM.
3. **Syncing the file but not the directory.** For a newly created or renamed file, the name itself needs an `fsync` on the folder.
4. **Retrying a failed `fsync` and trusting the second success.** On some systems the failed pages are marked clean and dropped. PostgreSQL changed to crash and recover from its log instead.
5. **Renaming across file systems.** `rename` cannot do it. A move then becomes copy and delete, which is not atomic.

## What strong engineers know

- **Memory shortage shows up as latency before it shows up as errors.** The kernel usually gives up file cache early, so reads that were served from RAM start going to disk. Watch major faults and disk reads, not just the "used memory" graph.
- **The out-of-memory killer may not pick the guilty process.** Allocation often succeeds and the shortage appears later, when pages are touched. Set limits per service so that the failure lands where the problem is.
- **Durability is a chain, and one weak link breaks it.** Your buffer, the library, the page cache, the file system and the drive's own cache must all pass the data on. When you claim "saved", know which of these you forced.
- **Crash bugs are found by testing crashes.** Code that survives `kill -9` has not been tested against power loss, since the page cache survives a killed process. Think through what is on disk if the machine stops between any two lines.
- **Page-sized thinking pays off.** Data used together should sit together. Random access over a large heap costs TLB misses and faults that a compact layout avoids.

## Practice

1. **Watch faults (30 min, Linux).** Run `/usr/bin/time -v` on a program that allocates a large array without touching it, then one that writes every page. *Done when* you can explain the difference in minor faults and resident size.
2. **Add the optimal policy (1 hour).** Write `opt(pages, frames)` that evicts the page used farthest in the future and add it to the table. *Done when* it never faults more than the others.
3. **Build a tiny journal (2 hours).** Keep a dictionary of account balances in a file. Log each transfer before applying it, and add a flag that "crashes" halfway. *Done when* restarting always gives a consistent total.

## Check yourself

<details><summary>1. Two processes print the same pointer value but see different data. How?</summary>

The value is a virtual address. Each process has its own page table, which maps that address to a different frame.
</details>

<details><summary>2. Why is `fork` fast even for a process using several gigabytes?</summary>

The memory is not copied. Both processes share frames marked read-only, and a page is copied only when one of them writes to it. The kernel still has to copy the page tables.
</details>

<details><summary>3. A server shows almost no free memory but runs well. Is something wrong?</summary>

Probably not. Linux uses spare RAM for the page cache and gives it back when programs need it. Look at available memory and swap activity.
</details>

<details><summary>4. You update a config file by opening it for writing and writing the new text. What can a crash leave behind?</summary>

An empty or half-written file, because opening for writing truncates it first. Write a temporary file, sync it, rename it over the original, then sync the directory.
</details>

<details><summary>5. Why can one large scan hurt an application that uses an LRU cache?</summary>

The scan touches many pages once. Each looks "recently used", so it pushes out the pages that are used again and again. Scan-resistant policies track frequency as well as recency.
</details>

## Watch and read

- [A Brief History of the BSD Fast Filesystem](https://www.youtube.com/watch?v=1BbMBdGPoHM), Marshall Kirk McKusick. How layout and crash safety problems were met over decades.
- [ZFS: The Last Word in File Systems, part 1](https://www.youtube.com/watch?v=NRoUC9P1PmA), Jeff Bonwick and Bill Moore. The copy-on-write design, from its creators.
- [ARC: a self-tuning replacement cache](https://www.youtube.com/watch?v=F8sZRBdmqc0), Bryan Cantrill, Papers We Love. Why plain LRU is not enough.
- [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/). The chapters on paging, TLBs, swapping and journaling.

## Sources

Checked December 2026.

- [Linux kernel documentation: x86-64 memory management](https://docs.kernel.org/arch/x86/x86_64/mm.html) (48-bit and 57-bit virtual addresses)
- [Linux kernel documentation: ext4 journal](https://docs.kernel.org/filesystems/ext4/journal.html) (journal replay and data modes)
- [Linux kernel documentation: transparent huge pages](https://docs.kernel.org/admin-guide/mm/transhuge.html) (huge page benefits and costs)
- [fsync(2)](https://man7.org/linux/man-pages/man2/fsync.2.html) (what it guarantees, and the directory entry)
- [rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html) (atomic replacement)
- [PostgreSQL wiki: fsync errors](https://wiki.postgresql.org/wiki/Fsync_Errors) (lost write-back errors and the fix)

_Last reviewed: 2026-12_
