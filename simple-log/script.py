fh=open("auth_sample.log","r")
dict={}
for cont in fh:
    lst=cont.split()
    if(lst[5]=="Failed"):
        if lst[9]=="from":
         
            if lst[10] not in dict:
                dict[lst[10]]=0
            dict[lst[10]]+=1
        else:
            i=9
            while(lst[i]!="from"):
                i+=1
            
            if lst[i+1] not in dict:
                dict[lst[i+1]]=0
            dict[lst[i+1]]+=1
fh.close()
for key in dict:
    if dict[key]>=5:
        print(f"{dict[key]} Suspicious login attempt detected from IP: {key}")