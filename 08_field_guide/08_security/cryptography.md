# Cryptography for engineers

> Mathematics that lets you keep secrets, detect changes and prove who sent something, even over a network you do not control.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 30 minutes | [Security principles](security_principles.md), [HTTP and TLS](../03_cs_core/dns_http_tls.md) | [CS213](../../02_year_2_core_computer_science/semester_4/CS213_security_foundations/README.md), [SAR304](../../03_majors/security_architecture/year_3/SAR304_applied_cryptography_and_pki_for_architects/README.md) |

## What it is and why it exists

You pay a shop from your phone on café Wi-Fi. Anyone nearby can capture the radio traffic. You need three things. Nobody else can read the payment. Nobody can change the amount without being caught. You are talking to the real shop, not to a copy.

Cryptography gives these as separate tools. Mixing them up is the most common mistake.

| You need | Meaning | Tool |
|---|---|---|
| Fingerprint of data | Same input gives the same short output | Hash |
| Proof a shared-key holder wrote it | Changes are detected | HMAC or another MAC |
| Secrecy plus change detection | Only key holders read it | Authenticated encryption (AEAD) |
| A shared key with a stranger | Agree over an open network | Key exchange |
| Proof anyone can check | One signer, many verifiers | Digital signature |
| Knowing whose public key it is | A trusted third party vouches | Certificate |
| Storing passwords | Slow to guess even if stolen | Password hashing |

A **key** is the secret number that makes an algorithm yours. The algorithms are public and studied by many people. Safety rests on the key.

**Never build your own.** Do not invent an algorithm, and do not implement a standard one for real use. Code can give correct output and still leak the key through timing or a reused random value. Use a well-maintained library, at the highest level it offers.

## How it works

### Hashes and HMAC

A cryptographic **hash function** such as SHA-256 turns any amount of data into 256 bits. It should be impractical to find the input from the output, or two inputs with the same output. Change one character and the whole result changes.

A plain hash proves nothing about who made it, because anyone can compute it. **HMAC** mixes a secret key into the hashing, so only a key holder can produce the correct tag. Payment and code hosting services use this to sign the webhooks they send you.

### Symmetric encryption with AEAD

**Symmetric** means the same key encrypts and decrypts. Use an **AEAD** mode (authenticated encryption with associated data), such as AES-GCM or ChaCha20-Poly1305. It hides the data and also rejects any modified message. The "associated data" is not hidden but is protected from change, for example a record ID, so a ciphertext cannot be moved to another record.

Each message needs a **nonce**, a number used once. Reusing a nonce with the same key in AES-GCM can break both secrecy and forgery protection.

### Public key cryptography

Here each side has a **key pair**: a public key to share and a private key to keep.

- **Key exchange.** Two parties each send a public value and both arrive at the same secret. The usual method today is elliptic-curve Diffie-Hellman, such as X25519.
- **Signatures.** The private key signs, and anyone with the public key verifies. Ed25519, ECDSA and RSA-PSS are common. Signatures protect software updates, tokens and certificates.

Public key operations are slow, so real protocols use them only to agree on a symmetric key, then use AEAD for the data. TLS 1.3, the protocol behind HTTPS (now specified in RFC 9846), works this way.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: ClientHello with its key exchange value
    S->>C: ServerHello with its key exchange value
    Note over C,S: Both now derive the same secret
    S->>C: Certificate, signature over the handshake, Finished (encrypted)
    Note over C: Check the certificate chain, name, dates and signature
    C->>S: Finished
    Note over C,S: Application data protected with AEAD
```

Key exchange alone does not tell you **who** is on the other side. Someone in the middle could run one exchange with you and another with the shop. The signature and certificate stop that.

### Certificates

A **certificate** says "this public key belongs to this name", signed by a **certificate authority** (CA). Your browser and operating system ship with a list of trusted root CAs.

```mermaid
flowchart TD
    R["Root CA: in your device's trust store"] -->|"signs"| I["Intermediate CA"]
    I -->|"signs"| L["Certificate for shop.example, with its public key"]
    L -->|"private key proves possession in the handshake"| H["Your HTTPS connection"]
```

Public certificates are getting shorter lived. Under a CA/Browser Forum rule, the maximum fell to 200 days in March 2026, and is set to fall to 100 days in March 2027 and 47 days in March 2029. Renewal therefore has to be automated.

### Passwords

Do not encrypt passwords, and do not use a fast hash for them. A thief with your database can try enormous numbers of guesses against a fast hash. Use a **password hashing function** that is deliberately slow and uses much memory: Argon2id first, then scrypt. A random **salt** per user means identical passwords give different records, and each must be attacked separately.

## Worked example

These programs use real library primitives, but they are teaching samples. Production systems should use a maintained library and a reviewed design.

**Password storage with scrypt**, using the cost OWASP lists:

```python
import hashlib
import hmac
import os

N, R, P = 2**17, 8, 1          # scrypt cost: N=2^17, r=8, p=1 uses 128 MiB per guess


def store(password):
    salt = os.urandom(16)      # new random salt for every password
    digest = hashlib.scrypt(password.encode(), salt=salt, n=N, r=R, p=P, maxmem=2**28)
    return f"scrypt${N}${R}${P}${salt.hex()}${digest.hex()}"


def verify(password, record):
    _, n, r, p, salt, digest = record.split("$")
    candidate = hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt),
                               n=int(n), r=int(r), p=int(p), maxmem=2**28)
    return hmac.compare_digest(candidate, bytes.fromhex(digest))


a, b = store("correct horse"), store("correct horse")
print("same password, same record? ", a == b)
print("right password verifies:    ", verify("correct horse", a))
print("wrong password verifies:    ", verify("correct house", a))
```

Output:

```text
same password, same record?  False
right password verifies:     True
wrong password verifies:     False
```

The record stores its own cost settings, so you can raise them later and still check old passwords.

**Hashing and HMAC.** `compare_digest` takes the same time wherever the first wrong character is, so response time does not reveal how close a guess was.

```python
import hashlib
import hmac
import secrets

for text in ["pay 100 rupees", "pay 900 rupees"]:
    print(f"{text!r} -> {hashlib.sha256(text.encode()).hexdigest()[:24]}...")

key = secrets.token_bytes(32)        # shared by the sender and the receiver only


def tag(message):
    return hmac.new(key, message, hashlib.sha256).hexdigest()


def accept(message, received_tag):
    return hmac.compare_digest(tag(message), received_tag)   # constant-time compare


message = b'{"order": 17, "amount": 100}'
sent_tag = tag(message)
print("untouched message accepted:", accept(message, sent_tag))
print("edited message accepted:   ", accept(message.replace(b"100", b"900"), sent_tag))
```

Output:

```text
'pay 100 rupees' -> 529221952c6d59d0959f496d...
'pay 900 rupees' -> efec7ac1bb7881e04c20acfb...
untouched message accepted: True
edited message accepted:    False
```

**Authenticated encryption** in Node, using its built-in crypto module:

```javascript
import { createCipheriv, createDecipheriv, randomBytes } from "node:crypto";

const key = randomBytes(32);                       // 256-bit key

function seal(plaintext, context) {
  const nonce = randomBytes(12);                   // never reuse a nonce with the same key
  const cipher = createCipheriv("aes-256-gcm", key, nonce);
  cipher.setAAD(Buffer.from(context));             // authenticated, not encrypted
  const body = Buffer.concat([cipher.update(plaintext, "utf8"), cipher.final()]);
  return { nonce, body, tag: cipher.getAuthTag() };
}

function open({ nonce, body, tag }, context) {
  const decipher = createDecipheriv("aes-256-gcm", key, nonce, { authTagLength: 16 });
  decipher.setAAD(Buffer.from(context));
  decipher.setAuthTag(tag);
  try {
    return Buffer.concat([decipher.update(body), decipher.final()]).toString("utf8");
  } catch {
    return "REJECTED";
  }
}

const box = seal("marks: 91", "student:42");
console.log("normal open:     ", open(box, "student:42"));
console.log("wrong context:   ", open(box, "student:43"));
const changed = Buffer.from(box.body);
changed[0] ^= 1;                                   // flip one bit of the ciphertext
console.log("one bit changed: ", open({ ...box, body: changed }, "student:42"));
```

Output:

```text
normal open:      marks: 91
wrong context:    REJECTED
one bit changed:  REJECTED
```

**Why key exchange works**, with toy numbers. This is for learning only. Real groups are enormously larger, and real protocols also authenticate the other side.

```python
# Toy Diffie-Hellman with tiny numbers. For learning only: never use this to protect data.
p, g = 23, 5                      # public: a prime and a base

alice_secret, bob_secret = 6, 15  # private, never sent
alice_public = pow(g, alice_secret, p)
bob_public = pow(g, bob_secret, p)
print("sent in the open:", alice_public, bob_public)

alice_shared = pow(bob_public, alice_secret, p)
bob_shared = pow(alice_public, bob_secret, p)
print("Alice computes:", alice_shared)
print("Bob computes:  ", bob_shared)
```

Output:

```text
sent in the open: 8 19
Alice computes: 2
Bob computes:   2
```

## Where it is used

- **HTTPS, SSH, VPNs and messaging apps** all combine key exchange, signatures and AEAD.
- **Disks and databases** use symmetric encryption at rest.
- **Git and package managers** use hashes to detect changed content, and signatures to show who published it. See [secure coding and supply chain](secure_coding_and_supply_chain.md).
- **Login tokens** are signed or MACed. See [identity and access management](identity_and_access_management.md).

### Key management

Most real failures are about keys, not algorithms. A key has a life: created from a secure random source, stored, used, rotated, revoked and destroyed.

Cloud key management services and hardware security modules (HSMs) keep keys that never leave the device. The common pattern is **envelope encryption**: a data key encrypts the data, and a master key in the key service encrypts the data key. You store the wrapped data key next to the data. Rotating the master key then does not require re-encrypting everything.

### Post-quantum cryptography

A large enough quantum computer running Shor's algorithm would break RSA and elliptic curves. No such machine exists for real key sizes today. But someone can record encrypted traffic now and decrypt it later, so long-lived secrets are already at risk.

NIST published three standards in August 2024:

| Standard | Algorithm | Job | Based on |
|---|---|---|---|
| FIPS 203 | ML-KEM | Key establishment | Lattices |
| FIPS 204 | ML-DSA | Signatures | Lattices |
| FIPS 205 | SLH-DSA | Signatures | Hash functions |

In March 2025 NIST also selected HQC, built on error-correcting codes, as a backup for ML-KEM, and said its standard would come later. A further signature scheme, FN-DSA (planned as FIPS 206), was not final at the time of review.

NIST's transition report, published in October 2026, deprecates quantum-vulnerable public key algorithms after 2030 and disallows them under its standards after 2035. TLS has a hybrid key exchange (RFC 10024) that combines X25519 with ML-KEM, so it stays safe if either one holds. Symmetric ciphers and hashes with large sizes, such as AES-256, are much less affected.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Symmetric (AES, ChaCha20) | Very fast, small keys | Both sides must already share the key |
| Public key | No prior shared secret, signatures anyone can check | Slow, needs certificates or key distribution |
| HMAC for tokens | Simple and fast | Every verifier can also forge |
| Signature for tokens | Verifiers cannot forge | Key pairs and rotation to manage |
| Higher password hashing cost | Slower guessing for thieves | More CPU and memory at every login |
| End-to-end encryption | The server cannot read content | Search, recovery and moderation become hard |
| Post-quantum or hybrid | Protection for long-lived secrets | Much larger keys and signatures, newer code |

## Common mistakes

1. **Calling encoding encryption.** Base64 hides nothing. Anyone can decode it.
2. **Hashing passwords with SHA-256.** Fast is exactly wrong for passwords.
3. **Encrypting without authentication.** Without a tag, changes can go unnoticed. Use AEAD.
4. **Using `random` for secrets.** Python's `random` is predictable. Use `secrets` or `os.urandom`.
5. **Turning off certificate checks** to make an error go away. This removes the proof of who you are talking to.
6. **Committing keys to Git.** Deleting the line later does not remove it from history. Rotate the key.
7. **Trusting the algorithm name inside a token.** The server must decide which algorithm and key it accepts.

## What strong engineers know

- **Misuse beats mathematics.** Reused nonces, skipped checks and leaked keys cause far more damage than broken algorithms. Choose libraries whose simplest call is the safe one.
- **Encryption only moves the problem to the key.** Ask who can use the key, how that is logged, and what happens when it leaks. If the application server can decrypt everything, so can whoever controls that server.
- **Plan to replace algorithms.** Store an algorithm and key version with every ciphertext and hash. Migrations such as post-quantum are painful mainly where the choice is hard-coded.
- **Expiry is an outage waiting to happen.** An expired certificate or a rotated key breaks things as surely as a bug. Monitor expiry dates and rehearse rotation before you need it.
- **A design with no threat model is decoration.** "We use AES-256" says nothing about who is kept out. Name the attacker and check that the key is out of their reach.

## Practice

1. **Raise the cost (20 min).** Time `hashlib.scrypt` with N = 2^14 and N = 2^17 on your machine. *Done when* you can say which you would use for a login and why.
2. **Signed webhook (1 hour).** Write a sender and a receiver that reject changed bodies and messages older than five minutes. *Done when* tests cover a good, an edited, an old and a replayed message.
3. **Read a certificate (30 min).** Open the padlock on a site you use. *Done when* you can name the subject, issuer, chain, expiry date and public key type.
4. **Key inventory (1 hour).** For one project, list every key and token, where it lives and who can read it. *Done when* each has an owner and a rotation method.

## Check yourself

<details><summary>1. A service stores SHA-256 of each password with a single shared salt. Name two problems.</summary>

SHA-256 is fast, so guessing is cheap. A shared salt means one guess can be checked against every user, and equal passwords produce equal records.
</details>

<details><summary>2. When would you choose a signature over HMAC?</summary>

When the verifier must not be able to create valid messages, or when many parties must verify without sharing a secret, as with software updates.
</details>

<details><summary>3. Diffie-Hellman gives both sides a secret. Why is it still unsafe alone?</summary>

It does not say who the other side is. A party in the middle can do a separate exchange with each. Signatures with certificates authenticate the exchange.
</details>

<details><summary>4. Your database column is encrypted, and the app holds the key. What does this protect against?</summary>

Stolen disks, backups or database dumps without the key. It does not protect against someone who takes over the application, since the app can decrypt.
</details>

<details><summary>5. Why care about quantum computers before they exist?</summary>

Traffic recorded today could be decrypted later. Data that must stay secret for many years needs post-quantum or hybrid protection now, and migrations take years.
</details>

## Watch and read

- [Diffie-Hellman key exchange](https://www.youtube.com/watch?v=YEBfamv-_do), Art of the Problem. The paint-mixing picture of key exchange.
- [How secure is 256 bit security?](https://www.youtube.com/watch?v=S9JGmA5_unY), 3Blue1Brown. Why guessing a key is hopeless.
- [How does SHA-256 work?](https://www.youtube.com/watch?v=f9EbD6iY9zI), learnmeabitcoin. The inside of a hash, animated.
- [No Way JOSE! Designing cryptography features for mere mortals](https://www.youtube.com/watch?v=RijGNytjbOI), Scott Arciszewski. Why libraries should be hard to misuse.

## Sources

Checked December 2026.

- [NIST: first three post-quantum standards](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards) (FIPS 203, 204, 205)
- [NIST: HQC selected, March 2025](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption)
- [NIST IR 8547, transition to post-quantum standards](https://csrc.nist.gov/pubs/ir/8547/final) (dates, record-now-decrypt-later)
- [NIST SP 800-38D: GCM](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38d.pdf) (nonce uniqueness)
- [RFC 9846: TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 10024: post-quantum hybrid key agreement for TLS 1.3](https://datatracker.ietf.org/doc/rfc10024/)
- [DigiCert: certificate lifetimes reduce to 47 days](https://www.digicert.com/blog/tls-certificate-lifetimes-will-officially-reduce-to-47-days)
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)

_Last reviewed: 2026-12_
