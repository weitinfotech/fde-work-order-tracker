from day01_drills import(
    standardClassifier,
    build_sla_classifier_map
)

from models import Incident


inc1=Incident(1,"P2",35,60)
inc2=Incident(1,"P1",-10,60)
inc3=Incident(3,"P3",62,60)

incidents=[inc1,inc2,inc3]

classifier = standardClassifier()

sla_stsus= build_sla_classifier_map(incidents,classifier)

print(sla_stsus)



