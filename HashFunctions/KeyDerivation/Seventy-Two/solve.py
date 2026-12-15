from pwn import remote
import json, string

USER = "k.barrymore@corp.bluerock.example"
# prefix = f"{TENANT}|{USER}|" is 71 bytes, so bcrypt (72-byte limit) only sees
# the FIRST byte of the password. Brute force that single character.
r = remote("socket.cryptohack.org", 13433)
r.recvline()
for c in string.ascii_letters + string.digits:
    r.sendline(json.dumps({"username": USER, "password": c + "a" * 71}).encode())
    resp = json.loads(r.recvline())
    if "Flag" in resp.get("msg", ""):
        print(resp["msg"])
        break
#crypto{53v3n7y_7w0_by73_c31l1n6}
