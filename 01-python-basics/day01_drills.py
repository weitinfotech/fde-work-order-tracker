
#if else work
sla=50



def slaFunc(x):
    if(x<=sla):
        print("Met")
    elif(x>sla and x<sla+10):
        print("Warning")
    else:
        print("breached")


slaFunc(50)
slaFunc(30)
slaFunc(20)
slaFunc(51)
slaFunc(60)    

#Enumeration

Tickets=["Swap","Forward","Spot"]

for x,value in enumerate(Tickets):
    print(f"Ticket {x} : {value}")


#Zip loop
clients=['A','B','C']
statuses=["OK","WARN","FAIL"]

for i in range(len(clients)):
    print(clients[i] + "->" + statuses[i] )

print(Tickets)

list1=["one","two","three","four","five"]

list2 = [x for x in list1 if 'e' in x]

list2.sort(reverse=True)

list3=list2

print(list3)

def funcNone(x):
    if x!=None:
        print(f"Welcome {x}")
    else:
        print("Supplied vale is None which is not acceptable")
    
funcNone("Dipesh")
funcNone("")
funcNone(None)

