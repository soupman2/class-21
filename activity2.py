marks=[34,56,25,46,29,36]
total=0
avg=0

for i in marks:
    total+=i
avg=total/len(marks)
print(avg)

print(marks[::-1])
print(min(marks))
print(max(marks))
marks.sort()
print(marks)
marks.reverse()
print(marks)