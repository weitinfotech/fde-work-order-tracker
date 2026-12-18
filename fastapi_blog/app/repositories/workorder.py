from typing import Protocol
from uuid import UUID
from fastapi_blog.app.models.workorder import WorkOrder

class WorkOrderRepo(Protocol):
    def add(self,work_order: WorkOrder) -> WorkOrder:
        ...
    def get(self,work_order_id: UUID) -> WorkOrder|None:
        ...
    def list_all(self) -> list[WorkOrder]:
        ...
        


class InMemoryWorkOrderRepo:
    def __init__(self):
        self._items: dict[UUID,WorkOrder] ={}

    def add(self,work_order: WorkOrder) -> WorkOrder:
        self._items[work_order.id]=work_order
        return work_order
    def get(self,work_order_id: UUID) -> WorkOrder|None:
        return self._items.get(work_order_id)
         
    def list_all(self) -> list[WorkOrder]:
        return list(self._items.values())