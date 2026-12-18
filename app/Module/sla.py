def classify(hours: float, *,sla_hour: float=8.0)->str:
    if hours<0:
        raise ValueError("hours must be >=0")
    return "breached" if hours > sla_hour else "ok" 
