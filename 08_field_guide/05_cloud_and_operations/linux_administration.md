# Running Linux servers

> Keeping a server healthy means knowing who may do what, what is running, where the logs are, and which resource is running out.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Linux and the shell](../02_programming/linux_and_the_shell.md), [Operating systems](../03_cs_core/operating_systems.md) | [OPS302](../../03_majors/devops_sre_platform_engineering/year_3/OPS302_linux_systems_administration_in_depth/README.md) |

## What it is and why it exists

Your application is deployed on a Linux server. At 2 a.m. it stops answering. The process might have crashed, the disk might be full, the machine might be out of memory, or a firewall rule might have changed. **System administration** is the skill of setting a server up so this rarely happens, and finding the cause quickly when it does.

It still matters with containers and managed clouds. Containers run on Linux, cloud virtual machines run it, and when a layer of tooling fails you end up reading the same logs and the same resource counters underneath.

## How it works

### Users and permissions

Every process runs as a **user** and belongs to **groups**. User ID 0 is `root`, which bypasses ordinary permission checks. Services should run as their own unprivileged users.

Each file has an owner, a group and three sets of read, write and execute bits: for the owner, the group and everyone else. `chmod 640` means the owner reads and writes, the group reads, others get nothing. On a directory, execute means "may pass through". `sudo` lets a named user run specific commands as another user and records that it happened.

### systemd and the boot

After the kernel starts, it runs one first process, PID 1. On most distributions that is **systemd**, which starts everything else and restarts what fails.

```mermaid
flowchart LR
    F["Firmware"] --> B["Boot loader"]
    B --> K["Kernel"]
    K --> S["systemd (PID 1)"]
    S --> T["Targets: groups of units"]
    T --> U1["Services"]
    T --> U2["Mounts"]
    T --> U3["Timers and sockets"]
```

systemd manages **units**: services, mounts, timers and more. A service is described by a small text file. This one needs a Linux machine with systemd, a `shop` user and the program in `/opt/shop`:

```text
# /etc/systemd/system/shop.service
[Unit]
Description=Shop API
Wants=network-online.target
After=network-online.target

[Service]
User=shop
ExecStart=/opt/shop/venv/bin/python -m shop
Restart=on-failure
RestartSec=2
MemoryMax=512M
CPUQuota=50%
NoNewPrivileges=true
ProtectSystem=strict
PrivateTmp=true
StateDirectory=shop

[Install]
WantedBy=multi-user.target
```

Two ideas are often confused. `Wants=` and `Requires=` say **which** units are pulled in. `After=` and `Before=` say **in what order**. One does not imply the other.

The commands to manage it need the same machine:

```bash
sudo systemctl daemon-reload          # after editing unit files
sudo systemctl enable --now shop      # start now and at every boot
systemctl status shop
journalctl -u shop --since "1 hour ago"
journalctl -p err -b                  # errors since this boot
journalctl -u shop -f                 # follow live
```

The **journal** collects output from all services. Whether it survives a reboot depends on the `Storage=` setting and, in `auto` mode, on whether `/var/log/journal` exists. Check before you need last night's logs.

### Packages, disks and network

A **package manager** (`apt` on Debian and Ubuntu, `dnf` on Fedora and Red Hat) installs software from signed repositories and tracks what depends on what. Prefer it to copying binaries by hand, because it is also how security fixes arrive.

Disks are divided into partitions or volumes, each formatted with a **filesystem** and **mounted** at a directory. `/etc/fstab` lists what to mount at boot.

| Question | Command |
|---|---|
| What disks exist? | `lsblk -f` |
| Which filesystem is full? | `df -h` |
| Out of inodes (too many small files)? | `df -i` |
| What is using the space? | `du -xh /var \| sort -h \| tail` |
| Which addresses and routes? | `ip addr`, `ip route` |
| What is listening, and which process? | `sudo ss -ltnp` |
| Does the name resolve? | `dig example.com` |
| Does the service answer? | `curl -v http://localhost:8000/healthz` |

### cgroups

A **control group** limits and measures a set of processes: CPU, memory, number of processes, input and output. systemd puts every service in its own cgroup, which is why `MemoryMax=` and `CPUQuota=` in the unit file work, and why stopping a service also stops its child processes. Containers use the same feature. `systemd-cgtop` shows use per group.

## Worked example

**Permissions use the first class that matches, and only that one.**

```python
def allowed(mode, owner, group, user, groups, action):
    if user == owner:
        bits = mode >> 6                # owner bits only
    elif group in groups:
        bits = mode >> 3                # group bits only
    else:
        bits = mode                     # everyone else
    return bool(bits & {"read": 4, "write": 2}[action])

for mode in (0o640, 0o044):
    print(f"file mode {mode:03o}, owner alice, group dev")
    for user, groups in [("alice", ["alice", "dev"]), ("bob", ["dev"]), ("carol", ["carol"])]:
        rights = [a for a in ("read", "write") if allowed(mode, "alice", "dev", user, groups, a)]
        print(f"  {user:6} {', '.join(rights) or 'nothing'}")
```

Output:

```text
file mode 640, owner alice, group dev
  alice  read, write
  bob    read
  carol  nothing
file mode 044, owner alice, group dev
  alice  nothing
  bob    read
  carol  read
```

In the second case the owner gets less than a stranger. (This model leaves out `root` and access control lists.)

**Ordering is a dependency graph.** Units that do not depend on each other can start at the same time:

```python
from graphlib import TopologicalSorter

after = {
    "network-online.target": [],
    "postgresql.service": ["network-online.target"],
    "redis.service": ["network-online.target"],
    "shop.service": ["postgresql.service", "redis.service"],
    "nginx.service": ["network-online.target"],
}
order = TopologicalSorter(after)
order.prepare()
step = 1
while order.is_active():
    ready = sorted(order.get_ready())
    print(f"step {step}: {', '.join(ready)}")
    order.done(*ready)
    step += 1
```

Output:

```text
step 1: network-online.target
step 2: nginx.service, postgresql.service, redis.service
step 3: shop.service
```

"Started" is not the same as "ready to accept connections", so applications should still retry their database connection.

**A CPU quota adds waiting time.** `CPUQuota=50%` with the usual 100 ms period means 50 ms of CPU in each 100 ms. For one thread starting at the beginning of a period:

```python
def wall_time(cpu_ms, quota=50, period=100):
    periods, rest = divmod(cpu_ms, quota)
    if rest == 0:
        periods, rest = periods - 1, quota
    return periods * period + rest

for cpu in (20, 50, 80, 200):
    print(f"needs {cpu:>3} ms of CPU -> finishes after {wall_time(cpu):>3} ms")
```

Output:

```text
needs  20 ms of CPU -> finishes after  20 ms
needs  50 ms of CPU -> finishes after  50 ms
needs  80 ms of CPU -> finishes after 130 ms
needs 200 ms of CPU -> finishes after 350 ms
```

Short requests are untouched and longer ones stall, while average CPU use on a graph can look modest.

## Where it is used

- **Web and database servers**, whether on a rented virtual machine or your own hardware.
- **Container hosts and Kubernetes nodes**, where a full disk or memory pressure shows up as pods failing.
- **CI runners and build machines**, which fill their disks with caches.
- **Embedded and edge devices**, which often run a small Linux with the same tools.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Long-term support release | Stability and years of security fixes | Older software versions |
| Frequent-release distribution | New software sooner | Upgrades more often |
| Run the app under systemd | Simple, direct, easy to debug | You manage its libraries on the host |
| Run the app in a [container](docker_and_containers.md) | The same files everywhere | Another layer to operate |
| Fix servers by hand | Fast the first time | Machines drift apart and nobody knows why |
| Configuration management or images | Rebuildable, reviewed in Git | Time to set up, see [infrastructure as code](infrastructure_as_code.md) |

## Common mistakes

1. **Running services as root.** A bug in the service then owns the whole machine. Give each service its own user.
2. **`chmod -R 777` to make an error go away.** It lets every user and process change those files. Find which user needs which access.
3. **Deleting a huge log and seeing no space return.** A process still has the file open, and the space is freed only when it closes it. Restart or signal the process, and set up log rotation.
4. **Reading "free" memory as available.** Linux uses spare memory for file cache and gives it back on demand. Look at the `available` column of `free`.
5. **Changing SSH settings and logging out to test.** Keep your current session open and test with a second one, or you may lock yourself out.
6. **A backup that was never restored.** You do not know it works.

**Hardening basics** for a new server:

- Install security updates automatically, and reboot when the kernel needs it.
- Log in with SSH keys and set `PasswordAuthentication no` (the OpenSSH default is `yes`). Disable direct root login.
- Allow only the ports you serve, with a firewall. Bind databases to private addresses.
- Remove unused services. Fewer listeners mean less to attack.
- Send logs off the machine, so they survive if it does not.

Scan or test only machines you own or have written permission to test.

## What strong engineers know

- **Work resource by resource.** For CPU, memory, disk and network, check utilisation, saturation (is work queuing?) and errors. This "USE method" from Brendan Gregg finds most problems faster than guessing from the symptom.
- **Load average is not CPU use.** On Linux it counts tasks running or waiting for a CPU, and also tasks in uninterruptible sleep, usually waiting for disk. A high load with an idle CPU points at storage.
- **Ask what changed.** Deployments, package updates, expired certificates and full disks cause far more outages than mysterious kernel behaviour. The journal and your deployment history answer this quickly.
- **Restarting destroys evidence.** Before you restart, spend one minute saving the logs, the process list and the memory and disk figures. Otherwise the same fault returns and you have learned nothing.
- **Sandboxing is nearly free.** A few lines such as `NoNewPrivileges=` and `ProtectSystem=strict` limit what a compromised service can do. `systemd-analyze security <unit>` lists what is still open.

A troubleshooting order for "the service is down":

```mermaid
flowchart TD
    A["Is the machine reachable?"] -->|"no"| N["Check provider console, network, firewall"]
    A -->|"yes"| B["systemctl status: is the service running?"]
    B -->|"no"| C["journalctl -u: why did it exit?"]
    B -->|"yes"| D["ss -ltnp: listening on the right address?"]
    D -->|"no"| E["Check configuration and startup logs"]
    D -->|"yes"| F["Disk, memory, CPU, then dependencies"]
    C --> F
```

## Practice

1. **Make a service (1 hour).** In a virtual machine, run a small web program under systemd with its own user. *Done when* it restarts after you kill it and starts after a reboot.
2. **Read a failure (1 hour).** Break the unit file in three ways (wrong path, wrong user, port in use). *Done when* you found each cause from `systemctl status` and `journalctl` alone.
3. **Fill the disk safely (1 hour).** On a throwaway virtual machine, fill a small filesystem, then delete a file that a process holds open. *Done when* you can explain `df` before and after closing it.
4. **Harden a server (half a day).** Apply the list above to your own virtual machine and sandbox your unit. *Done when* key login works, password login is refused, only intended ports listen, and you wrote down each change.

## Check yourself

<details><summary>1. A service has <code>After=postgresql.service</code> but no <code>Wants=</code>. Will PostgreSQL be started?</summary>

No. `After=` only sets the order if both are being started. Add `Wants=` or `Requires=` to pull it in.
</details>

<details><summary>2. <code>df -h</code> shows free space, but creating a file fails with "No space left on device". What do you check?</summary>

Inodes, with `df -i`. A filesystem with a fixed inode table can run out of them when it holds very many small files.
</details>

<details><summary>3. Why can a high load average appear on an idle CPU?</summary>

Tasks in uninterruptible sleep, usually waiting on disk or network storage, are counted in Linux's load average.
</details>

<details><summary>4. A process is killed suddenly and its own log shows nothing. Where do you look?</summary>

The kernel messages (`journalctl -k`) for an out-of-memory kill, and the unit's status, which shows the signal or the memory limit.
</details>

<details><summary>5. What is the difference between <code>enable</code> and <code>start</code>?</summary>

`start` runs the unit now. `enable` arranges for it to start at boot. `enable --now` does both.
</details>

## Watch and read

- [The Tragedy of systemd](https://www.youtube.com/watch?v=o_AIw9bGogo), Benno Rice, linux.conf.au. Why init systems changed, told fairly.
- [Containers From Scratch](https://www.youtube.com/watch?v=8fi7uSYlOdc), Liz Rice, GOTO 2018. Shows cgroups and namespaces in action.
- [The USE Method](https://www.brendangregg.com/usemethod.html), Brendan Gregg. A checklist for performance problems.
- [OverTheWire: Bandit](https://overthewire.org/wargames/bandit/). A legal practice server for learning the command line.

## Sources

Checked December 2026.

- [systemd.unit(5)](https://man7.org/linux/man-pages/man5/systemd.unit.5.html) (requirement and ordering dependencies)
- [systemd.exec(5)](https://man7.org/linux/man-pages/man5/systemd.exec.5.html) (sandboxing) and [systemd.resource-control(5)](https://man7.org/linux/man-pages/man5/systemd.resource-control.5.html) (`MemoryMax=`, `CPUQuota=`)
- [journald.conf(5)](https://man7.org/linux/man-pages/man5/journald.conf.5.html) (`Storage=`)
- [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html) (permission classes), [cgroups(7)](https://man7.org/linux/man-pages/man7/cgroups.7.html)
- [proc_loadavg(5)](https://man7.org/linux/man-pages/man5/proc_loadavg.5.html), [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), [free(1)](https://man7.org/linux/man-pages/man1/free.1.html)
- [sshd_config(5)](https://man7.org/linux/man-pages/man5/sshd_config.5.html) (defaults for password and root login)

_Last reviewed: 2026-12_
