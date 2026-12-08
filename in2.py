"""
def rot(c):
    return chr((ord(c) - 97 + 13) % 26 + 97)

def p2(a, b):
    n, m = len(a), len(b)
    INF = 10**9
    dp = [[[INF] * 2 for _ in range(m + 1)] for _ in range(n + 1)]

    for f in (0, 1):
        for j in range(m + 1):
            dp[n][j][f] = m - j

    for i in range(n - 1, -1, -1):
        for f in (0, 1):
            dp[i][m][f] = n - i

        for j in range(m - 1, -1, -1):
            for f in (0, 1):
                cur = rot(a[i]) if f else a[i]

                best = dp[i + 1][j + 1][f] + (cur != b[j])

                best = min(best,
                           1 + dp[i + 1][j][f ^ 1],
                           1 + dp[i][j + 1][f ^ 1])

                dp[i][j][f] = best

    return dp[0][0][0]

def rot(c):
    return chr((ord(c) - 97 + 13) % 26 + 97)

def p2(a, b):
    n, m = len(a), len(b)
    INF = 10**9
    dp = [[[INF] * 2 for _ in range(m + 1)] for _ in range(n + 1)]

    for f in (0, 1):
        for j in range(m + 1):
            dp[n][j][f] = m - j

    for i in range(n - 1, -1, -1):
        for f in (0, 1):
            dp[i][m][f] = n - i

        for j in range(m - 1, -1, -1):
            for f in (0, 1):
                cur = rot(a[i]) if f else a[i]

                best = dp[i + 1][j + 1][f] + (cur != b[j])

                best = min(best,
                           1 + dp[i + 1][j][f ^ 1],
                           1 + dp[i][j + 1][f ^ 1])

                dp[i][j][f] = best

    return dp[0][0][0]

a = input().strip()
b = input().strip()
print(p2(a, b))
"""
"""
#tug of war 

def p3(s):
    best = float('inf')
    for c in range(len(s)):
        vals = s[:c] + [2 * s[c]] + s[c + 1:]
        total = sum(vals)
        bits = 1
        for v in vals:
            bits |= bits << v
        t = total // 2
        while not (bits >> t) & 1:
            t -= 1
        best = min(best, total - 2 * t)
    return best

n = int(input())
s = [int(input()) for _ in range(n)]
print(p3(s))
"""
"""
# edit distance with costs (replce1 , insert 2, delete2)
def a2(a, b):
    n, m = len(a), len(b)
    d = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        d[i][0] = 2 * i
    for j in range(m + 1):
        d[0][j] = 2 * j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d[i][j] = min(d[i-1][j] + 2,
                          d[i][j-1] + 2,
                          d[i-1][j-1] + (a[i-1] != b[j-1]))
    return d[n][m]

a = input().strip()
b = input().strip()
print(a2(a, b))
"""
"""
# remove number then slipt two groups
def a3(s):
    best = float('inf')
    for skip in range(len(s)):
        vals = s[:skip] + s[skip+1:]
        total = sum(vals)
        bits = 1
        for v in vals:
            bits |= bits << v
        t = total // 2
        while not (bits >> t) & 1:
            t -= 1
        best = min(best, total - 2 * t)
    return best

s = list(map(int, input().split()))
print(a3(s))
"""
"""
#triangle with one free cell 

def a6(g):
    R = len(g)
    INF = 10**18
    d0 = [[INF] * R for _ in range(R)]
    d1 = [[INF] * R for _ in range(R)]
    d0[0][0] = g[0][0]
    d1[0][0] = 0
    for i in range(1, R):
        for j in range(i + 1):
            b0 = INF
            b1 = INF
            for k in (j, j - 1):
                if 0 <= k <= i - 1:
                    b0 = min(b0, d0[i-1][k])
                    b1 = min(b1, d1[i-1][k])
            d0[i][j] = b0 + g[i][j]
            d1[i][j] = min(b1 + g[i][j], b0)
    return min(min(d0[R-1][j], d1[R-1][j]) for j in range(R))

R = int(input())
g = [list(map(int, input().split())) for _ in range(R)]
print(a6(g))
"""
"""
 # encapsulation

class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        return "..."

class Dog(Animal):
    def sound(self):
        return "Woof"

class Cat(Animal):
    def sound(self):
        return "Meow"

for a in (Dog("Tommy"), Cat("Kitty")):
    print(a.name, a.sound())

"""
"""

#banking enscapsulation

class bankaccount:
    def __inti__ (self , owner ,balance = 0):
        self.owner = owner
        self__balance = balance

    def deposit(self , amount):
        if amount <= 0:
            return "Amount must be positive"
        self.__balance += amount
        return f"Deposited {amount}. Balance {self.__balance}"
    
    def withdraw(self, amount):
        if amount > self.__balance:
            return "Insufficient balance"
        self.__balance -= amount
        return f"Withdrew {amount}. Balance {self.__balance}"
def get_balance(self):
    return self.__balance
acc = bankaccount("Divya", 1000)
print (acc.deposit(500))
print (acc.withdraw(100))
print (acc.withdraw(250))
"""
"""
#employee payroll inheritance#

class Employee:
    def __init__(self, name, basic):
        self.name = name
        self.basic = basic
    def gross(self):
        return self.basic + 0.20 * self.basic + 0.10 * self.basic
    def net_salary(self):
        return self.gross() - 0.10 * self.gross()
class Manager(Employee):
    def __init__(self, name, basic, bonus):
        super().__init__(name, basic)
        self.bonus = bonus

    def net_salary(self):
        return super().net_salary() + self.bonus


print(Employee("Ravi", 10000).net_salary())
print(Manager("Sita", 10000, 2000).net_salary())

"""
"""
# bubble short #

arr = list(map(int, input().split()))
n = len(arr)
for i in range(n):
    for j in range(0, n-i-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
print(arr)
"""
"""
# automorpic number##


n = int(input())
square = n * n
if str(square).endswith(str(n)):
    print("Automorphic Number")
else:
    print("Not Automorphic")
"""
"""
# neon number##

n = int(input())
square = n * n
total = 0
while square > 0:
    digit = square % 10
    total += digit
    square //= 10
if total == n:
    print("Neon Number")
else:
    print("Not Neon")
"""





    











        




        
    




 
      
      
    


            
                








            



    
    


