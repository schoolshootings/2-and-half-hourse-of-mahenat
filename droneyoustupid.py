string = "catcatcatmoonhillskycatcatcattreepondleafcatcatcat"

patterninput = input("Input the pattern: ")



    
def main():


    patternstore = []
    checkpattern = []
    count = 0

    fword = -1
    eword = len(patterninput)-1
    for i in range(len(patterninput)):
        patternstore.append(patterninput[i])

    totalruncycles = (len(string) - len(patterninput) ) +1

    for i in range(totalruncycles):

        fword +=1
        eword +=1
        checkpattern = []

        for j in range(fword,eword):
            checkpattern.append(string[j])
            if checkpattern == patternstore:
                count +=1

        

    print(count)

main()
