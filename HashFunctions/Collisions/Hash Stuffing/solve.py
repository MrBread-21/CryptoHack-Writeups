from pwn import remote
import json

# pad() adds n bytes of value n, but never adds a full block of padding.
# So "A"*31 is padded to "A"*31 + b"\x01", which is exactly our second message -> same hash
m1 = b"A" * 31
m2 = b"A" * 31 + b"\x01"

r = remote("socket.cryptohack.org", 13405)
r.recvline(); r.recvline()
r.sendline(json.dumps({"m1": m1.hex(), "m2": m2.hex()}).encode())
print(r.recvline())
#crypto{Always_add_padding_even_if_its_a_whole_block!!!}
