from pwn import remote
import json

r = remote("socket.cryptohack.org", 13372)
r.recvline()
send = lambda d: (r.sendline(json.dumps(d).encode()), json.loads(r.recvline()))[1]

# key = sha256(long_to_bytes(int(time.time()))), constant within one second.
# Encrypt all-zero bytes to leak the keystream, then XOR with the flag (same second).
ct = bytes.fromhex(send({"option": "get_flag"})["encrypted_flag"])
ks = bytes.fromhex(send({"option": "encrypt_data", "input_data": "00" * len(ct)})["encrypted_data"])
print(bytes(a ^ b for a, b in zip(ct, ks)))
#crypto{t00_f4st_t00_furi0u5}
