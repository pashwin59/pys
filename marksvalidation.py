theory = int(input("Enter theory marks: "))
practical = int(input("Enter practical marks: "))
if theory < 0 or theory > 100 or practical < 0 or practical > 50:
    print("Invalid marks entered")
else:
    if theory >= 40 and practical >= 20:
        print("Result: PASS")
    else:
        print("Result: FAIL")
