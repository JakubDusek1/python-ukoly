jmeno = "Martin"

i = len(jmeno) - 1
while i>=0:
    print(jmeno[i])
    i -=1

i = 0
jmeno2=""
while i<len(jmeno):
    pismeno = jmeno[i]
    if i==0:
        pismeno="m"
    jmeno2 += pismeno 
    i += 1
print (jmeno2)

jmeno = "Martin"
jmeno = jmeno.lower()
print(jmeno)

jmeno = "Martin"
jmeno = jmeno.replace("M","m")
print (jmeno)