masteringPython = input(" Are you mastering Python ? (yes, no): ").lower().strip()

Experiece = int(input(" How many years of experience ? "))

degree = input(" you have university degree in computer science or completed Bootcamp ? (yes, no): ").lower().strip()

if masteringPython == "yes" and (Experiece >= 2 or degree == "yes"):
    print(" congratulations! ,you have been accepted to the next stage of interviews ")

else:
    print(" sorry! ,current qualifications don\'t match the job requirements ")