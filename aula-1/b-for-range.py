# for com range() itera sobre uma sequência de números.
# range(stop)           → 0 até stop-1
# range(start, stop)    → start até stop-1
# range(start, stop, step) → start até stop-1, de step em step

for i in range(5):
    print(i)   # 0 1 2 3 4

for i in range(2, 8):
    print(i)   # 2 3 4 5 6 7

for i in range(0, 10, 2):
    print(i)   # 0 2 4 6 8

# range() com step negativo conta de trás pra frente:
for i in range(5, 0, -1):
    print(i)   # 5 4 3 2 1
