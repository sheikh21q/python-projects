print("Grading System ")
subjects= ["maths", "science", "english", "social"]
total=0
for sub in subjects:
    subj= float(input(sub + ": "))
    total += subj

average= total/ len(subjects)
print("Average score: " + str(average))
if average < 50 :
    print("E")
elif average >=50 and average <60 :
    print("D")
elif average >=60 and average <70 :
    print("C")
elif average >=70 and average <80 :
    print("B")
else:
    print("A")