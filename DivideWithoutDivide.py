def divide(ourDivided, ourdivisor):
    sign = (-1 if((ourDivided < 0)^
                 (ourdivisor < 0))else 1);

    ourDivided = abs(ourDivided);
    ourdivisor = abs (ourdivisor);
 
    quotientNumber = 0
    tempNumber = 0 

    for i in range (31, -1, -1):

        if(tempNumber + (ourdivisor << i )<= ourDivided):
            tempNumber += ourdivisor << i
            quotientNumber |= 1 << i

    if sign == -1 :
        quotientNumber =-quotientNumber
    return quotientNumber

a = int(input ("Enter a for a/b :"))
b = int(input ("Enter a for a/b :"))
print("result of",a,"/",b,"is",divide(a,b))