#Hindele 5 4.2 töö mängud ja programmid loenditega
#Valisin: Trips traps trull


vali = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
    ]

mängija1 = "X"
võitja = " "

for rida in vali:
    print(rida)

for käik in range(9):
    print("kord on mängija ühel", mängija1)

    while True:
        rida = int(input("Sisesta rida 1-3: ")) - 1
        veerg = int(input("Sisesta veerg 1-3: ")) - 1
    
        if vali[rida][veerg] == " ":
            vali[rida][veerg] = mängija1
            break
        else:
            print("See ruut või veerg on juba kinni! Vali teine.")

    for rida in vali:
        print(rida)


 


    if vali[0][0] == mängija1 and vali[0][1] == mängija1 and vali[0][2] == mängija1:
        võitja = mängija1
    if vali[1][0] == mängija1 and vali[1][1] == mängija1 and vali[1][2] == mängija1:
        võitja = mängija1
    if vali[2][0] == mängija1 and vali[2][1] == mängija1 and vali[2][2] == mängija1:
        võitja = mängija1
    if vali[0][0] == mängija1 and vali[1][0] == mängija1 and vali[2][0] == mängija1:
        võitja = mängija1
    if vali[0][1] == mängija1 and vali[1][1] == mängija1 and vali[2][1] == mängija1:
        võitja = mängija1
    if vali[0][2] == mängija1 and vali[1][2] == mängija1 and vali[2][2] == mängija1:
        võitja = mängija1
    if vali[0][0] == mängija1 and vali[1][1] == mängija1 and vali[2][2] == mängija1:
        võitja = mängija1
    if vali[0][2] == mängija1 and vali[1][1] == mängija1 and vali[2][0] == mängija1:
        võitja = mängija1



        if võitja != " ":
            print("Võitis mängija", võitja)
        break

    if mängija1 == "X":
        mängija1 = "O"
    else:
        mängija1 = "X"


if võitja == " ":
    print("Mäng jäi viiki.")