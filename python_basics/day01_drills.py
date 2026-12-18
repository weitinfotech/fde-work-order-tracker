
#if else work
sla=50



def slaFunc(x):
    if(x<=sla):
        print("Met")
    elif(x>sla and x<sla+10):
        print("Warning")
    else:
        print("breached")


# slaFunc(50)
# slaFunc(30)
# slaFunc(20)
# slaFunc(51)
# slaFunc(60)    

#Enumeration

Tickets=["Swap","Forward","Spot"]

def enumfunc(tickets:list) -> None:
    for x,value in enumerate(tickets):
        print(f"Ticket {x} : {value}")

# enumfunc(Tickets)

#Zip loop
clients=['A','B','C']
statuses=["OK","WARN","FAIL"]

def clintstatus(client: list, status:list)-> None:
    for i in range(len(client)):
        print(client[i] + "->" + status[i] )

# clintstatus(clients,statuses)

# print(Tickets)

list1=["one","two","three","four","five"]

list2 = [x for x in list1 if 'e' in x]

list2.sort(reverse=True)

list3=list2

# print(list3)

def funcNone(x):
    if x!=None:
        print(f"Welcome {x}")
    else:
        print("Supplied vale is None which is not acceptable")
    
# funcNone("Dipesh")
# funcNone("")
# funcNone(None)

from .models import Incident
from .protocol import SlaClassifier

inc1=Incident(1,"P2",35,60)
inc2=Incident(2,"P1",-10,60)
inc3=Incident(3,"P3",62,60)

# print(inc1)
class standardClassifier:
    def classify(self, incident: Incident) -> str:
        if incident.elapsed_min<0:
            return "not right elapse time"
        elif incident.elapsed_min<=incident.sla_limit_min:
            return "within_sla"
        else:
            return "breached"


def get_stauts(
        incdent: Incident,
        classifier: SlaClassifier
)-> str:
    return classifier.classify(incdent)

def build_sla_classifier_map(
        incidents: list[Incident],
        classifier: SlaClassifier
        ) -> dict[int,str]:
        return{
            incident.incident_id: classifier.classify(incident)
            for incident in incidents
        } 

#set Comprehension

def get_set_value(
        incdents: list[Incident]
)-> set[str]:
    return{
       incdent.priority.strip().upper()
       for incdent in incdents
       if incdent.priority.strip()
    }

from .exception import IncidentDataError

def parse_int(val : str)-> int:
    try:
        return int(val)
    except ValueError as error:
        raise IncidentDataError(
          f"invalid time lapse {val}"
        ) from error
