# Structure of AES

**Category:** Symmetric Ciphers / How AES Works · **Points:** 15

**Challenge files:** [`matrix.py`](matrix.py)

## Idea

AES works on a 4x4 state matrix. `matrix2bytes` just flattens the rows back into 16 bytes.

## Solution

```python
def matrix2bytes(matrix):
    return bytes(sum(matrix, []))  # flatten the rows

matrix = [
    [99, 114, 121, 112],
    [116, 111, 123, 105],
    [110, 109, 97, 116],
    [114, 105, 120, 125],
]
print(matrix2bytes(matrix))
#crypto{inmatrix}
```

## Flag

```text
crypto{inmatrix}
```
