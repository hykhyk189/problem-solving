class Solution:
    def peopleAwareOfSecret(self, n: int, delay: int, forget: int) -> int:
        alive = [0] * (forget) # index가 나이, 
        alive[0] = 1
        mod = 10**9 + 7

        for day in range(1, n):
            added = 0
            for i in range(delay - 1, forget - 1):
                added += alive[i]
                added %= mod

            for i in range(forget - 1, 0, -1):
                alive[i] = alive[i - 1]
            alive[0] = added

            print("day", day, ": ", alive, added)

        return sum(alive) % mod
