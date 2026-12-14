# Collider

**Category:** Hash Functions / Collisions · **Points:** 50

**Challenge files:** [`13389.py`](13389.py)

## Idea

MD5 is broken: use a classic Wang et al. MD5 collision (two 128-byte blocks with the same MD5). Submitting both as "documents" triggers the "system crash" that leaks the flag.

## Solution

```python
from pwn import remote
import json

# Well-known MD5 collision (Wang et al.), from https://www.mscs.dal.ca/~selinger/md5collision/
a = bytes.fromhex("d131dd02c5e6eec4693d9a0698aff95c2fcab58712467eab4004583eb8fb7f89"
                  "55ad340609f4b30283e488832571415a085125e8f7cdc99fd91dbdf280373c5b"
                  "d8823e3156348f5bae6dacd436c919c6dd53e2b487da03fd02396306d248cda0"
                  "e99f33420f577ee8ce54b67080a80d1ec69821bcb6a8839396f9652b6ff72a70")
b = bytes.fromhex("d131dd02c5e6eec4693d9a0698aff95c2fcab50712467eab4004583eb8fb7f89"
                  "55ad340609f4b30283e4888325f1415a085125e8f7cdc99fd91dbd7280373c5b"
                  "d8823e3156348f5bae6dacd436c919c6dd53e23487da03fd02396306d248cda0"
                  "e99f33420f577ee8ce54b67080280d1ec69821bcb6a8839396f965ab6ff72a70")

r = remote("socket.cryptohack.org", 13389)
r.recvline()
for doc in (a, b):  # same MD5, different documents -> "system crash"
    r.sendline(json.dumps({"document": doc.hex()}).encode())
    print(r.recvline())
#crypto{m0re_th4n_ju5t_p1g30nh0le_pr1nc1ple}
```

## Flag

```text
crypto{m0re_th4n_ju5t_p1g30nh0le_pr1nc1ple}
```
