#Fadairo Shaback 
#Bu24csc1174


status = int(input("Enter your filing status (0 - Single, 1 - Married Filing Jointly, 2 - Married Filing Separately, 3 - Head of Household): "))
income = float(input("Enter your taxable income: "))

a = [8350, 16700, 8350, 11950]
b = [33950, 67900, 33950, 45500]
c = [82250, 137050, 68525, 117450]
d = [171550, 208850, 104425, 190200]
e = [372950, 372950, 186475, 372950]

rate = [0.10, 0.15, 0.25, 0.28, 0.33, 0.35]


if status < 0 or status > 3:
    print("Error: invalid filing status")
    exit()
    tax = 0.0

v = income - a[status]
w = income - b[status]
x = income - c[status]
y = income - d[status]
z = income - e[status]


if income <= a[status]:
    tax = income * rate[0]
elif income <= b[status]:
    tax = a[status] * rate[0] + (v) * rate[1]
elif income <= c[status]:
    tax = a[status] * rate[0] + (b[status] - a[status]) * rate[1] + (w) * rate[2]
elif income <= d[status]:
    tax = a[status] * rate[0] + (b[status] - a[status]) * rate[1] + (c[status] - b[status]) * rate[2] + (x) * rate[3]
elif income <= e[status]:
    tax = a[status] * rate[0] + (b[status] - a[status]) * rate[1] + (c[status] - b[status]) * rate[2] + (d[status] - c[status]) * rate[3] + (y) * rate[4]
else:
    tax = a[status] * rate[0] + (b[status] - a[status]) * rate[1] + (c[status] - b[status]) * rate[2] + (d[status] - c[status]) * rate[3] + (e[status] - d[status]) * rate[4] + (z) * rate[5]

print("Tax is: $", format(tax, ",.2f"))