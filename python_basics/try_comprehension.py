from day01_drills import get_set_value
from models import Incident


inc1=Incident(1,"P2  ",35,60)
inc2=Incident(1,"P1",-10,60)
inc3=Incident(3,"P3",62,60)

inc4=Incident(1,"p3   ",35,60)
inc5=Incident(1,"P1",-10,60)
inc6=Incident(3," ",62,60)

incidents=[inc1,inc2,inc3,inc4,inc5,inc6]

prior_set=get_set_value(incidents)

print(prior_set)