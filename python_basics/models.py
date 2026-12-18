from dataclasses import dataclass

@dataclass(frozen=True,slots=True)
class Incident:
    incident_id: int
    priority: str
    elapsed_min: int
    sla_limit_min: int