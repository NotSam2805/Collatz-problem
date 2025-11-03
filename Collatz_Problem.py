def countTerms(num):
    terms = 1
    while(num != 1):
        terms += 1
        if(num % 2 == 0):
            num /= 2
        else:
            num *= 3
            num += 1
    return terms

def printSequence(num):
    while(num != 1):
        if(num % 2 == 0):
            num /= 2
        else:
            num *= 3
            num += 1
        print(str(num))

def findMostTerms(limit):
    termCount = 0
    mostTermsNum = 0
    for i in range(1, limit):
        terms = countTerms(i)
        if(terms > termCount):
            termCount = terms
            mostTermsNum = i
            print ("Current most terms: " + str(termCount))
    return mostTermsNum

num = int(input("Enter limit number: "))
num = findMostTerms(num)
print("There are " + str(countTerms(num)) + " terms in the sequence for " + str(num))

ans = input("Show sequence?")
if(ans == "y" or ans == "yes"):
    printSequence(num)