class Solution:
    def addBinary(self, a: str, b: str) -> str:
        m = len(a)
        n = len(b)
        x,y = m-1,n-1
        carry = 0
        res = ""
        while x >= 0 or y >= 0:
            bit_1 = int(a[x]) if x >= 0 else 0
            bit_2 = int(b[y]) if y >= 0 else 0

            total = bit_1 ^ bit_2 ^ carry

            carry = 1 if bit_1+bit_2+carry >= 2 else 0
            # print(total)
            res += str(total)

            x -= 1
            y -= 1
        if carry:
            res += "1"
        return "".join(res[::-1])