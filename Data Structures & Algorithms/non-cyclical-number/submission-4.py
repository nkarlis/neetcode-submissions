class Solution:
    def isHappy(self, n: int) -> bool:
        visit = set()
        while n not in visit:
            visit.add(n)
            n = self.total(n)
            if n == 1:
                return True
        return False


    def total(self, n):
        s = 0
        while n:
            digit = n % 10
            n //= 10
            s = s + digit * digit
        return s
