# Storage: disks, SSDs and NVMe

> Storage keeps data when the power is off. How a device works inside decides which access patterns are fast and when your data is really safe.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [The memory hierarchy](memory_hierarchy.md) | [CS203](../../02_year_2_core_computer_science/semester_3/CS203_operating_systems/README.md), [CLD305](../../03_majors/cloud_engineering/year_3/CLD305_cloud_storage_and_managed_databases/README.md) |

## What it is and why it exists

RAM is fast but forgets everything when power is lost. **Persistent storage** keeps it. It is much larger, much cheaper per byte and much slower.

Two numbers describe how fast a device is:

- **IOPS:** input/output operations per second. It matters for many small reads and writes scattered around, such as database lookups.
- **Throughput:** megabytes or gigabytes per second. It matters for large sequential transfers, such as video or backups.

**Latency**, the wait for one operation, is a third. A device can have high throughput and still make each small request wait.

## How it works

### Hard disks

A **hard disk drive** (HDD) stores bits magnetically on spinning platters. To reach data, an arm moves to the right track (**seek**) and waits for the platter to rotate (**rotational latency**). Both are mechanical and take milliseconds. Once in place, data streams quickly. So hard disks are good at sequential work, poor at random work, and still used where cost per terabyte matters most.

### Solid-state drives

A **solid-state drive** (SSD) stores bits as charge in **flash memory** cells. Nothing moves, so random reads are far faster. Flash has a strange rule:

- Data is read and written in **pages** (a few KB).
- A written page cannot be overwritten. It must be erased first.
- Erasing works only on a whole **block** of many pages.

So the drive never updates in place. It writes the new version to a fresh page and marks the old one stale. A layer inside the drive, the **flash translation layer**, tracks where each logical page now lives.

```mermaid
flowchart TD
    W["Write to logical page 7"] --> N["Put the data in a fresh flash page"]
    N --> M["Update the map: page 7 is here now"]
    M --> S["Old copy becomes stale"]
    S --> F{"Running out of empty blocks?"}
    F -->|"yes"| G["Garbage collection: pick a block with few valid pages"]
    G --> C["Copy its valid pages elsewhere"]
    C --> E["Erase the block, now it is free"]
    F -->|"no"| D["Done"]
```

Those extra copies mean the drive writes more than you asked. The ratio of flash writes to your writes is **write amplification**. It matters because each cell survives only a limited number of erases. The drive spreads erases evenly (**wear levelling**) and keeps spare capacity (**over-provisioning**) to make garbage collection cheaper.

When you delete a file, the drive does not know. The **TRIM** command (also called discard) tells it which pages are no longer needed, so it stops copying them. Linux can do this periodically with `fstrim`.

### NVMe

The connection matters too. **SATA** was designed in the era of hard disks: its AHCI interface has one command queue of 32 entries. **NVMe** was designed for flash over PCI Express and allows up to 65,535 queues with up to 64K commands each, so many CPU cores can send requests without waiting for each other. An SSD does many things at once, and you only see that speed when you give it many requests at once.

### When is data really saved?

A successful write usually means the data is in the operating system's memory, not on the device.

```mermaid
flowchart LR
    A["your program's buffer"] -->|"write or flush"| B["OS page cache (RAM)"]
    B -->|"fsync"| C["device"]
    C --> D["persistent media"]
```

**fsync** asks the operating system to push a file's data to the device and waits for confirmation. On Linux, a new or renamed file also needs an fsync on its directory. Databases rely on this: before changing their data files, they append the change to a **write-ahead log** and fsync it. See [transactions and storage engines](../03_cs_core/transactions_and_storage_engines.md).

### RAID

**RAID** combines several drives to survive failures or go faster. The name comes from a 1988 paper by Patterson, Gibson and Katz.

| Level | How | Survives | Usable space | Note |
|---|---|---|---|---|
| RAID 0 | Stripe data across drives | No failure | All | Speed only |
| RAID 1 | Mirror | One drive in a pair | Half | Simple |
| RAID 5 | Stripe with one parity | One drive | All but one drive | Small writes cost extra reads |
| RAID 6 | Stripe with two parities | Two drives | All but two drives | Safer during long rebuilds |
| RAID 10 | Stripe across mirrors | One per mirror pair | Half | Common for databases |

### Block, file and object

| Kind | You get | Examples | Fits |
|---|---|---|---|
| **Block** | A raw disk of numbered blocks | A local SSD, cloud volumes such as Amazon EBS | Databases, operating systems |
| **File** | Folders and files, shared by path | ext4, NTFS, network file systems such as NFS | Shared documents, applications that expect files |
| **Object** | Whole objects addressed by a key, over HTTP | Amazon S3 and similar | Backups, media, logs, data lakes |

Object stores scale almost without limit, but they are not a file system: you normally replace an object rather than edit part of it.

## Worked example

### IOPS and throughput are different

```python
def hdd_iops(seek_ms, rpm):
    half_turn_ms = 60_000 / rpm / 2          # average wait for the sector to come round
    return 1000 / (seek_ms + half_turn_ms)

def mb_per_s(iops, block_kb):
    return iops * block_kb / 1000

disk = hdd_iops(seek_ms=8, rpm=7200)         # example drive
for name, iops, block_kb in (("hard disk, random 4 KB", disk, 4),
                             ("SSD, random 4 KB (example)", 100_000, 4),
                             ("SSD, random 128 KB (example)", 20_000, 128)):
    print(f"{name:30s} {iops:9,.0f} IOPS  {mb_per_s(iops, block_kb):8,.1f} MB/s")
```

Output:

```text
hard disk, random 4 KB                82 IOPS       0.3 MB/s
SSD, random 4 KB (example)       100,000 IOPS     400.0 MB/s
SSD, random 128 KB (example)      20,000 IOPS   2,560.0 MB/s
```

The third line does a fifth as many operations as the second, yet moves over six times more data.

### Write amplification, measured

A small flash translation layer: 128 blocks of 64 pages, garbage collection that picks the block with the fewest valid pages. We fill part of the drive, then keep overwriting.

```python
PAGES_PER_BLOCK, BLOCKS = 64, 128
PHYSICAL = PAGES_PER_BLOCK * BLOCKS

def lcg(seed=7):
    while True:
        seed = (seed * 1103515245 + 12345) % 2**31
        yield seed >> 8

def write_amplification(used_fraction, pattern="random", host_writes=60_000):
    """Flash translation layer: pages are written once; space returns only by erasing a whole block."""
    logical = int(PHYSICAL * used_fraction)
    where = {}                                   # logical page -> block that holds it
    live = [set() for _ in range(BLOCKS)]        # valid logical pages in each block
    free = list(range(1, BLOCKS))
    current, filled, flash_writes = 0, 0, 0

    def program(page):
        nonlocal current, filled, flash_writes
        if filled == PAGES_PER_BLOCK:
            current, filled = free.pop(), 0
        if page in where:
            live[where[page]].discard(page)      # the old copy is now stale
        where[page] = current
        live[current].add(page)
        filled += 1
        flash_writes += 1

    def host_write(page):
        while len(free) < 3:                     # garbage collection
            victim = min((b for b in range(BLOCKS) if b != current and b not in free),
                         key=lambda b: len(live[b]))
            for p in sorted(live[victim]):
                program(p)                       # copy the pages that are still needed
            free.insert(0, victim)               # erase
        program(page)

    for page in range(logical):                  # fill the drive once
        host_write(page)
    flash_writes, random = 0, lcg()
    for i in range(host_writes):                 # then overwrite
        host_write(next(random) % logical if pattern == "random" else i % logical)
    return flash_writes / host_writes

print("used  random  sequential")
for used in (0.50, 0.75, 0.90):
    print(f"{used:4.0%}  {write_amplification(used):6.2f}  {write_amplification(used, 'sequential'):10.2f}")
```

Output:

```text
used  random  sequential
 50%    1.25        1.00
 75%    2.26        1.00
 90%    5.99        1.00
```

The fuller the drive, the more valid data each erased block still holds, so random writes get much more expensive. Sequential overwrites leave whole blocks stale, which costs nothing extra. Real drives are far more complex, but the shape is the same.

### Parity can rebuild a lost drive

RAID 5 stores the XOR of the data blocks. XOR everything that survives and the missing block returns.

```python
from functools import reduce

def xor(blocks):
    return bytes(reduce(lambda a, b: a ^ b, column) for column in zip(*blocks))

disks = [b"ACCOUNTS", b"PAYMENTS", b"INVOICES"]      # three data blocks, same size
parity = xor(disks)
print("parity:", parity.hex())

lost = 1                                             # disk 1 dies
survivors = [d for i, d in enumerate(disks) if i != lost] + [parity]
print("rebuilt:", xor(survivors).decode())
```

Output:

```text
parity: 584c4c4d59434553
rebuilt: PAYMENTS
```

### Replace a file safely

Writing over a file in place can leave half old and half new data after a crash. The usual pattern is: write a temporary file, fsync it, then rename it over the original.

```python
import os
import tempfile

def safe_write(path, data):
    """Replace a file so that a crash leaves either the old content or the new."""
    folder = os.path.dirname(os.path.abspath(path))
    fd, temp = tempfile.mkstemp(dir=folder)
    with os.fdopen(fd, "wb") as f:
        f.write(data)
        f.flush()                      # Python's buffer -> operating system
        os.fsync(f.fileno())           # operating system's cache -> device
    os.replace(temp, path)             # atomic rename over the old file
    if os.name == "posix":             # make the rename itself durable
        dir_fd = os.open(folder, os.O_RDONLY)
        os.fsync(dir_fd)
        os.close(dir_fd)

with tempfile.TemporaryDirectory() as d:
    target = os.path.join(d, "balance.txt")
    safe_write(target, b"balance=100\n")
    safe_write(target, b"balance=75\n")
    with open(target, "rb") as f:
        print(f.read().decode().strip())
    print("files left behind:", len(os.listdir(d)))
```

Output:

```text
balance=75
files left behind: 1
```

The new file gets the temporary file's permissions, so production code also copies the old permissions. It should remove the temporary file if a step fails.

## Where it is used

- **Databases** are shaped by storage. B-trees keep related keys in one page; log-structured engines turn random writes into sequential ones, which suits flash.
- **Cloud bills** charge separately for capacity, and often for IOPS or throughput. A slow service can be a volume that has hit its limit.
- **Data lakes** keep large files in object storage and read only the parts they need.
- **Kubernetes** asks for block or file volumes through storage classes.
- **Video and backup systems** still use large hard disks for cheap sequential storage.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| HDD | Cheapest large capacity | Very slow random access |
| SSD | Fast random access, no moving parts | Higher price per terabyte, limited erase cycles |
| Local NVMe in a cloud server | Lowest latency | Data is usually lost when the instance goes away |
| Network volume | Survives the server, can be snapshotted | Extra latency over the network |
| Object storage | Huge scale and high durability | Higher latency, whole-object changes |
| fsync on every commit | No confirmed data lost on power failure | Slower writes; batching commits reduces the cost |

## Common mistakes

1. **Treating RAID as a backup.** It survives a dead drive. It does not protect from deletion, corruption, ransomware or fire. Keep separate copies, and test restoring them.
2. **Believing `write` means saved.** Without fsync, a power cut can lose data your program reported as stored.
3. **Ignoring an fsync error and retrying.** After a failed fsync, Linux may already have dropped the dirty data, so a second call can succeed while the data is gone. PostgreSQL changed its behaviour after this came to light in 2018.
4. **Filling an SSD to the top.** Write amplification rises and performance falls. Leave free space.
5. **Benchmarking through the cache.** A test on a small file may only measure RAM. Use a tool such as `fio` with direct I/O and a large enough file, on a disposable volume.

## What strong engineers know

- **Sequential versus random still matters on SSDs.** The gap is smaller than on disks, but sequential writes mean less garbage collection, and large requests use the device's parallelism.
- **Queue depth hides in benchmarks.** A headline IOPS figure often comes from many requests in flight. A program that waits for each read before sending the next gets only a fraction of it.
- **Tail latency comes from housekeeping.** Garbage collection and full caches can make one request in a thousand much slower than the average. Watch percentiles, not the mean.
- **Durability is a chain.** Application, file system, controller cache, device and replication must all keep their promise. A claim that data is safe should say which failures it survives.
- **Silent corruption happens.** Drives can return wrong data without an error. Checksums, as used by ZFS and many databases, catch it, and regular scrubbing finds it while a good copy still exists.

## Practice

1. **Measure your own machine (1 hour).** Write 100 small records with and without `os.fsync` after each and time both. *Done when* you can explain the difference. Use a temporary folder.
2. **Add TRIM to the simulator (1 hour).** Add a function that discards a range of logical pages, discard a quarter of them at 90% used, and overwrite the rest. *Done when* write amplification drops and you can say why.
3. **Survive two failures (half a day).** Explain why XOR parity cannot rebuild two lost drives, then simulate RAID 1 and RAID 10 and count which two-drive failures lose data. *Done when* your counts match your reasoning.

## Check yourself

<details><summary>1. Why is a hard disk so much slower for random reads than sequential ones?</summary>

Each random read pays for a seek and a wait for rotation, which are mechanical. A sequential read pays once and then streams.
</details>

<details><summary>2. Why can an SSD not simply overwrite a page?</summary>

Flash cells must be erased before they are written again, and erasing works only on whole blocks that hold many pages. So the new data goes to a fresh page.
</details>

<details><summary>3. What does TRIM change for garbage collection?</summary>

The drive learns that some pages belong to deleted data, so it does not copy them when it clears a block. Less copying means lower write amplification.
</details>

<details><summary>4. A service writes a config file with open, write and close. After a power cut the file is empty. Why?</summary>

The data was still in the operating system's cache. It should write to a temporary file, fsync it, rename it over the old one and fsync the directory.
</details>

<details><summary>5. Your database is slow, throughput is low and CPU is idle. Which storage number would you check first?</summary>

IOPS and latency. Small random reads can hit the operation limit of a volume while moving very few megabytes per second.
</details>

## Watch and read

- [A brief history of the BSD Fast Filesystem](https://www.youtube.com/watch?v=1BbMBdGPoHM), Marshall Kirk McKusick, EuroBSDCon. How file system design followed disk behaviour.
- [Scaling ZFS for NVMe](https://www.youtube.com/watch?v=v8sl8gj9UnA), Allan Jude, EuroBSDCon 2022. What breaks when software built for disks meets fast flash.
- [Files are hard](https://danluu.com/file-consistency/), Dan Luu. Why saving a file correctly is difficult.

## Sources

Checked December 2026.

- [NVM Express: explained](https://nvmexpress.org/wp-content/uploads/2013/04/NVM_whitepaper.pdf) (queues, comparison with AHCI)
- [NVM Express specification 1.2a](https://www.nvmexpress.org/wp-content/uploads/NVM-Express-1_2a.pdf) (queue limits)
- [fsync(2) Linux manual page](https://man7.org/linux/man-pages/man2/fsync.2.html)
- [fstrim(8) Linux manual page](https://man7.org/linux/man-pages/man8/fstrim.8.html)
- [PostgreSQL wiki: fsync errors](https://wiki.postgresql.org/wiki/Fsync_Errors)
- [Patterson, Gibson and Katz: a case for redundant arrays of inexpensive disks](https://web.mit.edu/6.033/2015/wwwdocs/papers/Patterson88.pdf)
- [Modelling and managing SSD write amplification](https://arxiv.org/pdf/1504.00229)
- [AWS: storage architecture selection](https://docs.aws.amazon.com/wellarchitected/latest/performance-efficiency-pillar/storage-architecture-selection.html) (block, file, object)

_Last reviewed: 2026-12_
