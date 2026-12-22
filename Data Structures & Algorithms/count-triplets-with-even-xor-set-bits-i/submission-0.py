class Solution:
    def count_set_bits(self,n):
        count = 0
        while n:
            if n&1:
                count += 1
            n >>= 1
        return count&1
    def tripletCount(self, a: List[int], b: List[int], c: List[int]) -> int:
        even_a, odd_a = 0,0
        for num in a:
            if self.count_set_bits(num):
                odd_a += 1
            else:
                even_a += 1
        even_b, odd_b = 0,0
        for num in b:
            if self.count_set_bits(num):
                odd_b += 1
            else:
                even_b += 1
        
        even_c, odd_c = 0,0
        for num in c:
            if self.count_set_bits(num):
                odd_c += 1
            else:
                even_c += 1
        return even_a*even_b*even_c + even_a*odd_b*odd_c + odd_a*even_b*odd_c + odd_a*odd_b*even_c
        
        