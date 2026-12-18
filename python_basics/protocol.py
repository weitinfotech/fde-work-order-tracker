from typing import Protocol

from .models import Incident

#a classs which tell you can create any calssifier of sla but you need 
#incident to be its input
class SlaClassifier(Protocol):
    def classify(self, incident:Incident) -> str:
        ...