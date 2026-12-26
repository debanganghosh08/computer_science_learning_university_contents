# Docker and containers

> A container is an ordinary Linux process that the kernel shows a private view of the machine and gives a limited share of it.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Linux and the shell](../02_programming/linux_and_the_shell.md), [Operating systems](../03_cs_core/operating_systems.md) | [CS215](../../02_year_2_core_computer_science/semester_4/CS215_cloud_and_devops_foundations/README.md), [CLD303](../../03_majors/cloud_engineering/year_3/CLD303_containers_and_kubernetes/README.md) |

## What it is and why it exists

Your program works on your laptop. On the server it fails, because the server has a different Python version, is missing a system library, or already has something on port 8000.

A **container image** fixes this by packing the program together with the files it needs: libraries, runtime, configuration defaults. A **container** is a running copy of that image. The same image runs on your laptop, in the test pipeline and in production.

A container is not a small virtual machine:

| | Virtual machine | Container |
|---|---|---|
| What is virtualised | Hardware | The view of the operating system |
| Kernel | Each machine boots its own | Shares the host's kernel |
| Start-up work | Boot a whole operating system | Start a process |
| Isolation strength | Stronger: a small hypervisor boundary | Weaker: the whole kernel is shared |

This is why a Linux container needs a Linux kernel. Docker Desktop on Windows and macOS runs a Linux virtual machine and starts your containers inside it.

Docker did not invent the kernel features underneath. It made them easy: a simple file to describe an image, a way to share images, and one command to run them. Its first public demo was a five-minute talk at PyCon in 2013. The **Open Container Initiative (OCI)**, launched in June 2015, then turned the formats into open standards, so images built by one tool run on others.

## How it works

Three Linux features do most of the work.

**Namespaces** limit what a process can *see*. Each kind wraps one global resource:

| Namespace | What the container gets of its own |
|---|---|
| PID | Process numbers. Its first process is PID 1 |
| Network | Network devices, IP addresses, ports, routes |
| Mount | The list of mounted filesystems, so its own root directory |
| UTS | Hostname |
| IPC | Shared memory and message queues |
| User | User and group IDs. "root" inside can be a normal user outside |
| Cgroup | Its view of the cgroup tree |

**Control groups (cgroups)** limit what a process can *use*: CPU time, memory, number of processes, disk input and output. A namespace hides other processes; a cgroup stops you starving them.

**Union filesystems** build the container's root directory from stacked read-only layers, plus one thin writable layer on top. On Linux this is usually **OverlayFS**. Reading a file finds the topmost layer that has it. Writing to a file from a lower layer first copies it up (**copy-on-write**). Deleting it places a marker called a **whiteout** in the upper layer, which hides the file without removing it from below.

```mermaid
flowchart TD
    W["Writable layer (one per container, gone when the container is removed)"] --> A["Layer 3: your code (read only)"]
    A --> B["Layer 2: installed libraries (read only)"]
    B --> C["Layer 1: base image (read only, shared by many images)"]
```

When you type `docker run`, several programs cooperate:

```mermaid
sequenceDiagram
    participant C as docker CLI
    participant D as dockerd
    participant T as containerd
    participant R as runc
    participant K as Linux kernel
    C->>D: run image "shop-api:1.0"
    D->>T: pull the image if missing, create the container
    T->>R: start it from an OCI bundle
    R->>K: create namespaces and cgroup, set root directory
    R->>K: execute your program
    Note over R,K: runc then exits, your process keeps running
```

**containerd** manages images and container lifecycles. **runc** is the small tool that asks the kernel to create the container. Kubernetes can talk to containerd directly, without Docker.

The OCI publishes three specifications. The **image** spec says what an image is: a manifest, a configuration and a set of layers, each named by a hash of its content. The **runtime** spec says how to run an unpacked image. The **distribution** spec says how registries serve them.

A **registry** stores images: Docker Hub, GitHub Container Registry, and the registries of each cloud. A name such as `ghcr.io/acme/shop-api:1.0` is registry, repository and **tag**. A tag is a label that can be moved. A **digest** (`@sha256:...`) is the hash of the content and always means the same bytes.

In December 2026 the current line is Docker Engine 29 (29.10.2 was released on 10 December). Since 29.0, fresh installs store images with containerd's image store by default. Upgraded hosts keep the older `overlay2` driver until you switch.

## Worked example

**Why the order of a Dockerfile matters.** The builder reuses a layer from its cache when the instruction and its inputs are unchanged. Once one step misses, every later step runs again. This model uses a hash as the cache key:

```python
import hashlib

def digest(*parts):
    return hashlib.sha256("\n".join(parts).encode()).hexdigest()

def build(steps, files, cache):
    parent, log = "base image", []
    for instruction, inputs in steps:
        key = digest(parent, instruction, *[files[name] for name in inputs])
        log.append(f"{'CACHED' if key in cache else 'RUN   '}  {instruction}")
        cache.add(key)
        parent = key                      # the next key depends on this one
    return log

everything = ["requirements.txt", "app.py"]
install = ("RUN pip install -r requirements.txt", [])
slow = [("COPY . .", everything), install]
fast = [("COPY requirements.txt .", ["requirements.txt"]), install, ("COPY . .", everything)]

before = {"requirements.txt": "flask", "app.py": "print('v1')"}
after = {"requirements.txt": "flask", "app.py": "print('v2')"}   # one line of code changed

for name, steps in (("copy everything first", slow), ("copy requirements first", fast)):
    cache = set()
    build(steps, before, cache)           # the first build fills the cache
    print(name)
    for line in build(steps, after, cache):
        print("  " + line)
```

Output:

```text
copy everything first
  RUN     COPY . .
  RUN     RUN pip install -r requirements.txt
copy requirements first
  CACHED  COPY requirements.txt .
  CACHED  RUN pip install -r requirements.txt
  RUN     COPY . .
```

In the second order, changing code no longer reinstalls the libraries.

The same model has a catch: a `RUN` step is matched by its **command text**. `RUN pip install flask` stays cached even after a newer Flask is released. Pin versions, and rebuild without the cache on a schedule to pick up security fixes.

**Why deleting a secret does not remove it.** Layers are only added:

```python
layers = [
    ("FROM base",    {"/bin/sh": "shell"}),
    ("COPY . .",     {"/app/main.py": "code", "/app/.env": "API_KEY=example-123"}),
    ("RUN rm .env",  {"/app/.env": None}),          # None stands for a whiteout
]

view = {}
for _, changes in layers:
    for path, content in changes.items():
        if content is None:
            view.pop(path, None)
        else:
            view[path] = content

print("inside the container:", sorted(view))
for step, changes in layers:
    if changes.get("/app/.env"):
        print(f"still shipped in the layer made by '{step}':", changes["/app/.env"])
```

Output:

```text
inside the container: ['/app/main.py', '/bin/sh']
still shipped in the layer made by 'COPY . .': API_KEY=example-123
```

Anyone who can pull the image can read that layer. Keep secrets out with `.dockerignore`, and pass build-time secrets with `RUN --mount=type=secret`.

**A real Dockerfile.** It uses a **multi-stage build**: the first stage has the build tools, and the final image takes only the results.

```dockerfile
# syntax=docker/dockerfile:1
FROM python:3.14-slim AS build
WORKDIR /app
COPY requirements.txt .
RUN pip wheel --wheel-dir /wheels -r requirements.txt

FROM python:3.14-slim
RUN useradd --uid 10001 --no-create-home app
WORKDIR /app
# mount the built packages for this step only, so they never become a layer
RUN --mount=type=bind,from=build,source=/wheels,target=/wheels \
    pip install --no-cache-dir /wheels/*
COPY . .
USER 10001
EXPOSE 8000
CMD ["python", "-m", "shop"]
```

**Several services with Compose.** A `compose.yaml` file describes an application made of more than one container. Containers on the same Compose network find each other by service name.

```yaml
services:
  web:
    build: .
    ports: ["127.0.0.1:8000:8000"]
    environment:
      DATABASE_HOST: db
    depends_on:
      db:
        condition: service_healthy
  db:
    image: postgres:18
    environment:
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets: [db_password]
    volumes:
      - pgdata:/var/lib/postgresql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
      retries: 10
secrets:
  db_password:
    file: ./db_password.txt
volumes:
  pgdata:
```

Plain `depends_on` only controls start order. It does not wait for the database to accept connections, which is why the example adds a health check and `condition: service_healthy`.

The commands you will use daily (these need a Docker installation):

```bash
docker build -t shop-api:1.0 .
docker run --rm -p 127.0.0.1:8000:8000 --memory 256m --cpus 0.5 --cap-drop ALL shop-api:1.0
docker compose up --build
docker logs -f <container>
docker exec -it <container> sh
docker history shop-api:1.0       # which step added how many bytes
docker stats                      # live CPU and memory per container
```

## Where it is used

- **Development environments.** A new team member runs one Compose command and gets the database, cache and queue at the right versions.
- **CI pipelines.** Each job starts from a clean image, so old files cannot affect the result. See [CI/CD](ci_cd.md).
- **Production.** [Kubernetes](kubernetes.md) and the clouds' container services all take OCI images as the unit they deploy.
- **Machine learning.** An image fixes the framework and library versions that a model was trained and served with.

## Choices and trade-offs

| Base image | Gives you | Costs you |
|---|---|---|
| Full distribution | Familiar tools, easy debugging | Large, with more packages to patch |
| `-slim` variant | A good default: smaller, still standard | Some build tools are missing |
| Alpine | Very small | Uses a different C library (musl, not glibc), so some prebuilt programs and Python packages do not work or need compiling |
| Distroless or empty (`scratch`) | Little to attack | No shell, so you need other ways to debug |

| Where data lives | Use it for | Note |
|---|---|---|
| Writable layer | Nothing you care about | Gone when the container is removed |
| Named volume | Databases and other state | Managed by Docker, survives the container |
| Bind mount | Source code during development | Depends on the host's folder layout |
| tmpfs | Temporary secrets or scratch data | Held in memory |

**When not to use a container.** A desktop application, a job that needs its own kernel or kernel modules, or code from untrusted strangers is a poor fit for plain containers. For untrusted code, use a virtual machine or a sandboxed runtime such as gVisor or Kata Containers.

## Common mistakes

1. **Running as root.** Without user namespaces, root in the container is the root user as far as the kernel is concerned, only fenced in. Add a `USER` line, drop capabilities (the separate powers that root is made of), and never use `--privileged` to silence a permission error.
2. **Mounting the Docker socket into a container.** Whoever controls `/var/run/docker.sock` controls the daemon, and so the host.
3. **Deploying `latest`.** You cannot tell what is running or go back to it. Use a version tag, and the digest where it matters.
4. **Shell form for `CMD`.** `CMD python app.py` starts a shell as PID 1, and the shell may not pass the stop signal to your program. Use the JSON array form.
5. **Publishing ports without an address.** `-p 8000:8000` listens on every interface. On Linux, Docker's own firewall rules take effect before `ufw` rules, so `ufw` will not block it. Bind to `127.0.0.1` unless the world should reach it.
6. **No resource limits.** By default a container may use as much CPU and memory as the host allows, so one leak can take down its neighbours.

## What strong engineers know

- **PID 1 is special.** The first process in a PID namespace receives only the signals it has installed a handler for, even when they come from the host; `SIGKILL` and `SIGSTOP` from the host are the exception. So a program with no `SIGTERM` handler ignores `docker stop`, is killed after the wait, and loses requests in flight. Handle the signal or run with `--init`.
- **A small image is a by-product, not the goal.** Fewer packages mean fewer things to patch and faster pulls. But an image nobody can debug at 3 a.m. also has a cost, so plan how you will inspect it before choosing distroless.
- **Exit code 137 usually means the kernel killed you.** It is 128 plus signal 9. Check for an out-of-memory kill before reading your own logs for a bug, and check whether your runtime sizes its heap from the container limit or from the host's memory.
- **Images rot while standing still.** The bytes never change, but new vulnerabilities are found in them every week. Rebuild regularly, scan the result, and update pinned digests with an automated tool.
- **Layers are a cache and a distribution format.** Order instructions from rarely changed to often changed. Share one base image across services, and each host downloads it once.

## Practice

1. **See the cache (30 min).** Build an image twice, change one source line, and build again. Swap the order of the two `COPY` lines and repeat. *Done when* you can say for every step why it was cached or not.
2. **Shrink an image (1 hour).** Turn a single-stage build into a multi-stage one and compare `docker images` and `docker history`. *Done when* the final image has no compiler or package cache and the app still passes its tests.
3. **Run a small stack (2 hours).** Write a Compose file for a web app and PostgreSQL with a health check, a named volume and a non-root user. *Done when* data survives `docker compose down` followed by `up`, and the database port is not published.
4. **Build a container by hand (a weekend, Linux).** Follow Liz Rice's talk and create namespaces and a cgroup yourself in a virtual machine you can throw away. *Done when* your program shows its own hostname and sees only its own processes.

## Check yourself

<details><summary>1. What stops a process in one container from seeing processes in another, and what stops it using all the memory?</summary>

The PID namespace hides them. The memory controller of the cgroup sets the limit. They are separate features, and you can have either one without the other.
</details>

<details><summary>2. You add <code>RUN rm secrets.json</code> after copying it in. Is the image safe to publish?</summary>

No. The file is still in the earlier layer. The later layer only hides it. Rebuild without ever copying it, and change the secret if the image was shared.
</details>

<details><summary>3. Why might a Linux container image not run on a new ARM laptop?</summary>

The program inside is compiled for a CPU type. An image built only for x86-64 needs emulation on ARM. A multi-platform image holds one variant per platform behind one name.
</details>

<details><summary>4. A container exits immediately with code 0. What is the likely reason?</summary>

Its main process finished. A container lives as long as its first process, so a command that starts a background service and returns will end the container. Run the service in the foreground.
</details>

<details><summary>5. What is the difference between a tag and a digest?</summary>

A tag is a movable name chosen by the publisher. A digest is a hash of the content, so it can only ever refer to one thing.
</details>

## Watch and read

- [Containers From Scratch](https://www.youtube.com/watch?v=8fi7uSYlOdc), Liz Rice, GOTO 2018. Builds a tiny container runtime live. The best single explanation.
- [Cgroups, namespaces, and beyond](https://www.youtube.com/watch?v=sK5i-N34im8), Jérôme Petazzoni. The kernel features one by one.
- [The future of Linux Containers](https://www.youtube.com/watch?v=wW9CAH9nSLs), Solomon Hykes, PyCon 2013. Five minutes of history: Docker's public debut.
- [Docker's building best practices](https://docs.docker.com/build/building/best-practices/). Short and practical.

## Sources

Checked December 2026.

- [Docker Engine 29 release notes](https://docs.docker.com/engine/release-notes/29/) (current version)
- [containerd image store](https://docs.docker.com/engine/storage/containerd/) (default on fresh installs since 29.0)
- [Docker build cache invalidation](https://docs.docker.com/build/cache/invalidation/) and [best practices](https://docs.docker.com/build/building/best-practices/)
- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/) (shell and exec forms)
- [Compose: startup order](https://docs.docker.com/compose/how-tos/startup-order/)
- [Docker: packet filtering and firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/) (ufw), [resource constraints](https://docs.docker.com/engine/containers/resource_constraints/), [alternative runtimes](https://docs.docker.com/engine/daemon/alternative-runtimes/) (containerd and runc)
- [PostgreSQL official image notes](https://github.com/docker-library/docs/blob/master/postgres/content.md) (data path for 18)
- [About the Open Container Initiative](https://opencontainers.org/about/overview/) and the [OCI image spec](https://github.com/opencontainers/image-spec/blob/main/spec.md)
- [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html), [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html), [cgroups(7)](https://man7.org/linux/man-pages/man7/cgroups.7.html)
- [Linux kernel: OverlayFS](https://docs.kernel.org/filesystems/overlayfs.html) (copy up, whiteouts)

_Last reviewed: 2026-12_
