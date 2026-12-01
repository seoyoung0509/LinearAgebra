import numpy as np

P = np.array([
    [4000, 3500],
    [3000, 3500],
    [1500, 2000]
])

def T(x):
    return P @ np.array(x)

a = float(input("제품 A 생산 규모(만원, Enter=3): ") or 3)
b = float(input("제품 B 생산 규모(만원, Enter=2): ") or 2)

x = np.array([a, b])
y = np.array([1, 1])
cost = T(x)

for name, value in zip(["재료비", "인건비", "기타 경비"], cost):
    print(f"{name}: {value:,.0f}만원")
print(f"총제조원가: {cost.sum():,.0f}원")

print("\nT(e1):", T([1, 0]))
print("T(e2):", T([0, 1]))

print("\nT9(4x):", T(4 * x))
print("배수 관계 일치:", np.allclose(T(4 * x), 4 * T(x)))

print("\nT(x+y):", T(x + y))
print("덧셈 관계 일치:", np.allclose(T(x + y), T(x) + T(y)))