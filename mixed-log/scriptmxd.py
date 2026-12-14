with open("mixed_security.log") as fh:
    dct={}
    for cont in fh:
        line=cont.split()
        mal_ip=""
        #first typee
        if line[-2]=="401" or line[-2]=="403":
            mal_ip=line[-8]
        #second type
        elif line[5]=="Failed":
            mal_ip=line[-4]
        #third type
        elif line[-3]=="status=401":
            mal_ip=line[-4][7:]
        #fourth type
        elif line[-6]=="failure;":
            mal_ip=line[-2][6:] # "rhost=" is 6 chars, not 5
        #fifth type
        elif line[-5]=="DENY":
            mal_ip=line[-3]
        #filtering output
        if ":" in mal_ip:
            pos = mal_ip.rfind(":") # Find rightmost ":" cleanly without leaving a stray loop variable
            mal_ip = mal_ip[:pos] # Slice at pos, not i
        #putting into dct
        if mal_ip not in dct:
            if mal_ip=="":
                continue
            else:
                dct[mal_ip]=0
                dct[mal_ip]+=1    
        else:
            dct[mal_ip]+=1

#going thru the dct
print(dct)
for key in dct:
    if dct[key]>=3:
        print(f"{key} is suss")
