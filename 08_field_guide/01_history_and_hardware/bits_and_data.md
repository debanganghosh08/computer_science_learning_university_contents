# Bits, numbers and text: how data is represented

> A computer stores only bits. Numbers, letters and pictures are agreements about how to read them.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L2 | 25 minutes | Nothing. Basic Python helps | [FND102](../../01_year_1_foundations/semester_1/FND102_how_computers_work_bits_hardware/README.md), [CS202](../../02_year_2_core_computer_science/semester_3/CS202_computer_architecture_and_systems_programming/README.md) |

## What it is and why it exists

A **bit** is a value that is 0 or 1. A **byte** is a group of 8 bits, so it has 256 possible patterns. Two states are used because an electronic circuit can tell "low voltage" from "high voltage" reliably, even with noise. Ten levels would be much harder to keep apart.

The bits `01000001` can mean the number 65, the letter "A", a shade of grey or part of an instruction. Nothing in the memory says which. The program that reads them decides. Many bugs are two programs disagreeing about that decision.

You meet this when `0.1 + 0.2` is not `0.3`, when a name in Hindi turns into `à¤¨`, or when a counter suddenly becomes negative.

## How it works

### Binary and hexadecimal

In decimal, each position is worth ten times the one to its right. In **binary** it is two times. So `1011` is 8 + 0 + 2 + 1 = 11.

**Hexadecimal** (base 16, digits 0 to 9 and a to f) is a short way to write binary. One hex digit is exactly 4 bits, so one byte is two hex digits: `1111 1011` is `0xfb`. Memory dumps, colour codes and hashes are written in hex for this reason.

### Negative integers: two's complement

To store negative numbers, almost all computers use **two's complement**. In an 8-bit number the top bit is worth -128 instead of +128. All other bits keep their normal value.

So `11111011` is -128 + 64 + 32 + 16 + 8 + 2 + 1 = -5. The benefit is that the same adding circuit works for positive and negative numbers. To negate a number by hand, flip every bit and add 1.

An n-bit signed integer holds -2^(n-1) to 2^(n-1) - 1. For 32 bits that is about -2.1 billion to +2.1 billion. Going past the end is **overflow**. The C23 standard requires two's complement for signed integers, but overflowing a signed integer in C is still undefined behaviour: you may not assume it wraps.

### Fractions: IEEE 754 floating point

**Floating point** is scientific notation in binary. A number is stored as a sign, an exponent (where the point goes) and a fraction (the digits). The common 64-bit format, called double or binary64, is defined by the IEEE 754 standard.

```mermaid
flowchart LR
    X["64-bit double"] --> S["sign: 1 bit"]
    X --> E["exponent: 11 bits, stored plus 1023"]
    X --> F["fraction: 52 bits, after an assumed leading 1"]
    S --> V["value = sign x 1.fraction x 2 to the (exponent - 1023)"]
    E --> V
    F --> V
```

Two exponent patterns, all zeros and all ones, are reserved for special values: zero and very tiny numbers, infinity, and NaN ("not a number"). The formula in the diagram covers all the other, normal values.

A binary fraction can only be exact when it is a sum of halves, quarters, eighths and so on. One tenth is not. In binary it repeats forever, like one third does in decimal. The computer cuts it after 52 bits, so the stored value is very close to 0.1 but not equal. Add two such values and the small errors can show.

This is not a bug in your language. It is the price of fitting an enormous range into 64 bits. The gap between neighbouring doubles grows as numbers grow: above 2^53, not every integer can be stored.

### Text: Unicode and UTF-8

**ASCII**, from the 1960s, gives numbers 0 to 127 to English letters, digits and symbols. It has no room for Devanagari, Tamil, Chinese or most accented letters. For years, different regions used different tables for the numbers above 127, and files became unreadable when moved.

**Unicode** fixes the first half of the problem. It aims to give one number, called a **code point**, to every character of every writing system. It is written like `U+0915`, the Devanagari letter क. Version 18.0, released in September 2026, has 172,808 characters.

An **encoding** fixes the second half: how to turn code points into bytes. **UTF-8** uses 1 to 4 bytes.

```mermaid
flowchart TD
    C["Code point"] --> A{"How large is it?"}
    A -->|"up to U+007F"| B1["1 byte: 0xxxxxxx"]
    A -->|"up to U+07FF"| B2["2 bytes: 110xxxxx 10xxxxxx"]
    A -->|"up to U+FFFF"| B3["3 bytes: 1110xxxx 10xxxxxx 10xxxxxx"]
    A -->|"up to U+10FFFF"| B4["4 bytes: 11110xxx then three 10xxxxxx"]
```

The design is clever. ASCII text is already valid UTF-8. A byte that starts with `10` is always a continuation, so a reader that lands in the middle of a character can find the next start.

### Byte order

A 4-byte number has to be laid out in memory in some order. **Big-endian** puts the most significant byte first. **Little-endian** puts it last. x86 processors are little-endian. Internet protocols send the most significant byte first, called network byte order. Any binary file format or protocol must state its order.

### Compression in one idea

Compression stores the same information in fewer bits by using patterns. Frequent things get short codes and rare things get long ones. **Lossless** compression (ZIP, PNG) returns the exact original. **Lossy** compression (JPEG, MP3) throws away detail that people are unlikely to notice.

## Worked example

**Two's complement and overflow.** `value & 0xFF` keeps the low 8 bits, which is what an 8-bit register would do.

```python
def bits(value, width=8):
    return format(value & (2**width - 1), f"0{width}b")

def signed(pattern):
    value = int(pattern, 2)
    return value - 2**len(pattern) if pattern[0] == "1" else value

for n in (5, -5, 127, -128, -1):
    print(f"{n:5d}  {bits(n)}  0x{n & 0xFF:02x}")

print("127 + 1 in 8 bits reads as", signed(bits(127 + 1)))
```

Output:

```text
    5  00000101  0x05
   -5  11111011  0xfb
  127  01111111  0x7f
 -128  10000000  0x80
   -1  11111111  0xff
127 + 1 in 8 bits reads as -128
```

**Inside a float.** `struct` gives the raw bytes, and `Decimal` prints the exact value that was stored.

```python
import struct
from decimal import Decimal

def float_parts(x):
    raw = format(struct.unpack(">Q", struct.pack(">d", x))[0], "064b")
    return raw[0], raw[1:12], raw[12:]

sign, exponent, fraction = float_parts(0.1)
print("sign    ", sign)
print("exponent", exponent, "=", int(exponent, 2), "- 1023 =", int(exponent, 2) - 1023)
print("fraction", fraction)
print("0.1 is really", Decimal(0.1))
print("0.1 + 0.2 =", 0.1 + 0.2, "| equal to 0.3?", 0.1 + 0.2 == 0.3)
print("2**53 as float, plus 1:", float(2**53) + 1)
```

Output:

```text
sign     0
exponent 01111111011 = 1019 - 1023 = -4
fraction 1001100110011001100110011001100110011001100110011010
0.1 is really 0.1000000000000000055511151231257827021181583404541015625
0.1 + 0.2 = 0.30000000000000004 | equal to 0.3? False
2**53 as float, plus 1: 9007199254740992.0
```

**UTF-8 by hand, then byte order.** Each branch copies the pattern from the diagram. `>> 6` drops the low 6 bits and `& 0x3F` keeps only them.

```python
def utf8(cp):
    """Encode one code point by hand."""
    if cp < 0x80:
        return bytes([cp])
    if cp < 0x800:
        return bytes([0xC0 | cp >> 6, 0x80 | cp & 0x3F])
    if cp < 0x10000:
        return bytes([0xE0 | cp >> 12, 0x80 | cp >> 6 & 0x3F, 0x80 | cp & 0x3F])
    return bytes([0xF0 | cp >> 18, 0x80 | cp >> 12 & 0x3F,
                  0x80 | cp >> 6 & 0x3F, 0x80 | cp & 0x3F])

for ch in ("A", "\u00e9", "\u0915", "\U0001F642"):
    mine = utf8(ord(ch))
    assert mine == ch.encode("utf-8")
    print(f"U+{ord(ch):04X}  length {len(mine)}  " + " ".join(f"{b:08b}" for b in mine))

n = 0x0A0B0C0D
print("big-endian   ", n.to_bytes(4, "big").hex(" "))
print("little-endian", n.to_bytes(4, "little").hex(" "))
```

Output:

```text
U+0041  length 1  01000001
U+00E9  length 2  11000011 10101001
U+0915  length 3  11100000 10100100 10010101
U+1F642  length 4  11110000 10011111 10011001 10000010
big-endian    0a 0b 0c 0d
little-endian 0d 0c 0b 0a
```

**Compression from scratch.** Huffman coding (1952) builds short codes for common symbols by repeatedly joining the two rarest groups.

```python
import heapq
from collections import Counter

def huffman_codes(text):
    # (count, tie breaker, {symbol: code so far})
    heap = [(n, i, {ch: ""}) for i, (ch, n) in enumerate(sorted(Counter(text).items()))]
    heapq.heapify(heap)
    order = len(heap)
    while len(heap) > 1:
        n1, _, left = heapq.heappop(heap)          # the two rarest groups
        n2, _, right = heapq.heappop(heap)
        joined = {c: "0" + code for c, code in left.items()}
        joined.update({c: "1" + code for c, code in right.items()})
        heapq.heappush(heap, (n1 + n2, order, joined))
        order += 1
    return heap[0][2]

text = "aaaaaaaabbbbccd"
codes = huffman_codes(text)
for ch in sorted(codes):
    print(ch, text.count(ch), codes[ch])
packed = sum(len(codes[ch]) for ch in text)
print(f"{len(text) * 8} bits as bytes, {packed} bits with Huffman codes")
```

Output:

```text
a 8 1
b 4 01
c 2 001
d 1 000
120 bits as bytes, 25 bits with Huffman codes
```

No code is the start of another, so the bit stream can be read without separators. (A real file must also store the code table.) The DEFLATE format inside gzip and ZIP combines Huffman coding with replacing repeated strings by references to earlier copies.

## Where it is used

- **Money.** Payment systems store amounts as whole numbers of the smallest unit (paise, cents) or in a decimal type. They do not use binary floating point.
- **Time.** Unix time counts seconds from 1 January 1970. A signed 32-bit counter runs out on 19 January 2038, so systems are moving to 64 bits.
- **Spaceflight.** In 1996 the first Ariane 5 rocket was lost after software converted a 64-bit floating point value into a 16-bit signed integer that could not hold it.
- **Web and APIs.** HTML, JSON and source code are mostly UTF-8. JSON numbers read by JavaScript become doubles, so large IDs are sent as strings.
- **Machine learning.** Models use 16-bit and smaller formats to save memory and time, trading precision for speed.

## Choices and trade-offs

| Choice | Gives you | Costs you | Use it for |
|---|---|---|---|
| Fixed-size integer | Speed, exact results | A hard limit | Counters, IDs, indexes |
| Big integer | No limit | Slower, more memory | Cryptography, exact arithmetic |
| Binary float | Huge range, hardware speed | Small rounding errors | Science, graphics, machine learning |
| Decimal type or scaled integer | Exact decimal fractions | Slower or more code | Money, tax, billing |
| UTF-8 | Compact for ASCII, the web default | Characters have different lengths | Files and networks |
| UTF-16 | Used inside Java, JavaScript and Windows | Surrogate pairs, byte order | When the platform requires it |

## Common mistakes

1. **Comparing floats with `==`.** Use a tolerance, such as `math.isclose`, chosen to suit the size of your numbers.
2. **Assuming one character is one byte.** `len` of a UTF-8 byte string is not the number of letters. Even counting code points is not enough: what a reader sees as one letter, such as a consonant with a vowel sign, can be several code points.
3. **Reading text without stating the encoding.** The default differs between systems. Pass `encoding="utf-8"` when you open files.
4. **Ignoring the size limit.** An auto-increment ID in 32 bits will run out on a busy table. Choose 64 bits at the start.
5. **Confusing encoding, encryption and hashing.** Base64 and UTF-8 are encodings. Anyone can reverse them. They protect nothing.

## What strong engineers know

- **Data has no type until you give it one.** Every file, packet and column needs an agreed format, size, byte order and encoding. Writing these down prevents a whole class of integration bugs.
- **Decode at the edge, encode at the edge.** Turn bytes into text as soon as they arrive, work with text inside, and turn it back only when writing out. Mixing the two in the middle causes double encoding.
- **Float addition is not associative.** `(a + b) + c` can differ from `a + (b + c)`. This is why parallel sums and GPU training can give slightly different results from run to run.
- **Sorting and comparing text is harder than storing it.** The same visible letter can be written as one code point or two. Normalise (Unicode defines NFC and NFD) before comparing user names or searching.
- **Compression depends on the data.** Already compressed or encrypted data does not shrink again. Compress before encrypting, and take care when secrets and attacker-controlled text share a compressed stream, because the size can leak information.

## Practice

1. **Write the decoder (1 hour).** Write `decode_utf8(data)` that returns a list of code points, without using `.decode`. *Done when* it round-trips the four characters above and rejects a lone continuation byte.
2. **Break the money (30 min).** Starting from zero, add `0.10` to a float 1,000 times, then do the same with `decimal.Decimal("0.10")`. *Done when* you can explain both totals.
3. **Huffman decoder (2 hours).** Encode a paragraph into a bit string and decode it back using only the code table. Compare the size with Python's `zlib.compress`. *Done when* the decoded text is identical and you can say why `zlib` does better on long repeated phrases.

## Check yourself

<details><summary>1. What is the 8-bit two's complement pattern for -20?</summary>

20 is 00010100. Flip the bits to 11101011 and add 1, giving 11101100. Check: -128 + 64 + 32 + 8 + 4 = -20.
</details>

<details><summary>2. Why can 0.5 be stored exactly but 0.1 cannot?</summary>

0.5 is one half, a power of two. One tenth is not a finite sum of powers of two, so its binary form repeats forever and has to be cut off.
</details>

<details><summary>3. How many bytes does a UTF-8 character take if its first byte starts with 1110?</summary>

Three. The number of leading ones in the first byte gives the length, and the next two bytes start with 10.
</details>

<details><summary>4. A file written on one machine shows 16777216 where 1 was expected, when read as a 32-bit integer. What happened?</summary>

The byte order was wrong. The bytes 01 00 00 00 mean 1 in little-endian and 16,777,216 (2 to the 24th) in big-endian.
</details>

<details><summary>5. An API returns an ID 9007199254740993 and the browser shows 9007199254740992. Why?</summary>

JavaScript numbers are doubles, which cannot hold every integer above 2^53. Send such IDs as strings.
</details>

## Watch and read

- [Floating point numbers](https://www.youtube.com/watch?v=PZRI1IfStY0), Computerphile. The scientific notation idea, slowly and clearly.
- [Characters, symbols and the Unicode miracle](https://www.youtube.com/watch?v=MijmeoH9LT4), Computerphile. Why UTF-8 is designed the way it is.
- [Plain text](https://www.youtube.com/watch?v=gd5uJ7Nlvvo), Dylan Beattie, NDC Copenhagen 2022. The history of text encodings, with many real mistakes.
- [Python tutorial: floating-point arithmetic](https://docs.python.org/3/tutorial/floatingpoint.html). Short and practical.

## Sources

Checked December 2026.

- [RFC 3629: UTF-8](https://datatracker.ietf.org/doc/rfc3629/) (byte patterns, code point range)
- [RFC 20: ASCII format for network interchange](https://www.rfc-editor.org/rfc/rfc20.html) (1969, citing the 1968 ASCII standard)
- [Huffman, A Method for the Construction of Minimum-Redundancy Codes, 1952](https://ieeexplore.ieee.org/document/4051119)
- [Unicode 18.0.0](https://www.unicode.org/versions/Unicode18.0.0/) (character count, release)
- [Python documentation: floating-point arithmetic](https://docs.python.org/3/tutorial/floatingpoint.html) (binary64, representation error)
- [WG14 N2412](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n2412.pdf) (two's complement in C23)
- [RFC 791, appendix B](https://www.rfc-editor.org/rfc/rfc791.html) (network byte order)
- [RFC 1951: DEFLATE](https://www.rfc-editor.org/info/rfc1951/) (LZ77 and Huffman coding)
- [GNU Gnulib manual: the year 2038 problem](https://www.gnu.org/software/gnulib/manual/html_node/Avoiding-the-year-2038-problem.html)
- [University of Minnesota: the explosion of the Ariane 5](https://www-users.cse.umn.edu/~arnold/disasters/ariane.html)

_Last reviewed: 2026-12_
