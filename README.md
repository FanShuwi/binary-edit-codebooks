# Five binary edit-metric codebooks

Every insertion, deletion and substitution costs one. Each codebook contains fixed-length binary words. Its size certifies a lower bound on $E_2(n,d)$.

| Length $n$ | Distance $d$ | Public table, December 2, 2026 | This codebook |
|---:|---:|---:|---:|
| 16 | 5 | 70 | [75](binary_n16_d5_M75.txt) |
| 20 | 5 | 501 | [513](binary_n20_d5_M513.txt) |
| 20 | 7 | 44 | [48](binary_n20_d7_M48.txt) |
| 23 | 7 | 140 | [144](binary_n23_d7_M144.txt) |
| 24 | 7 | 210 | [216](binary_n24_d7_M216.txt) |

The starting codes and comparison values are from [Abraham Yeung's fixed-length edit-metric table](https://abrahamyeung.com/edit-codes/). The sizes above improve those five named entries. Optimality is open.

Run `python3 verify.py` to check the SHA-256 digest, alphabet, length, uniqueness and exact minimum distance of each list. It compares all 168,747 unordered pairs by dynamic programming and needs only the Python standard library. The [manifest](manifest.json) records the public source URLs, baseline checksums and search parameters. [Search sources, seeds and replay instructions](search-and-seeds.zip)

These are research notes developed with OpenAI ChatGPT/Codex. The mathematical arguments and finite computations are provided for independent review.
