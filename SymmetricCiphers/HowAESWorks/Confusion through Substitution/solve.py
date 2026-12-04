exec(open("sbox.py").read().split("state =")[0])  # loads s_box and inv_s_box

state = [
    [251, 64, 182, 81],
    [146, 168, 33, 80],
    [199, 159, 195, 24],
    [64, 80, 182, 255],
]

def sub_bytes(s, sbox=s_box):
    return [[sbox[b] for b in row] for row in s]

print(bytes(sum(sub_bytes(state, sbox=inv_s_box), [])))
#crypto{l1n34rly}
