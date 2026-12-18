from fastapi import APIRouter,HTTPException,Depends, Request
from typing import Annotated
from uuid import uuid4
from http import HTTPStatus
from pydantic import ValidationError
from fastapi_blog.app.repositories.workorder import WorkOrderRepo

from fastapi_blog.app.models.workorder import WorkOrderCreate, WorkOrder, WorkOderList




router= APIRouter(
    prefix="/work-orders",
    tags=["work orders"]
)

work_orders=[]

@router.post("", status_code=HTTPStatus.CREATED)
def create_Work_Order(payload: WorkOrderCreate) -> WorkOrder:
    
    try:
        work_order=WorkOrder(
            id=uuid4(),
            title= payload.title,
            description= payload.description,
            equipment_id=  payload.equipment_id,
            status= "402"
        )

        work_orders.append(work_order) 
        
        return work_order
    except ValidationError as exp:
        print (exp.errors())
        raise HTTPException(
            status_code=422,
            detail="Work order validation failed"
        ) from exp
    




#Dependency function
def get_repository(request: Request)-> WorkOrderRepo:
    return request.app.state.repository

#depency alias 
RepositoryDep= Annotated[
    WorkOrderRepo,
    Depends(get_repository)
]

@router.get("",response_model=WorkOderList)
def get_work_orders(repo: RepositoryDep)-> WorkOderList:

    work_orders=repo.list_all()
    return WorkOderList(
        item= work_orders,
        total=len(work_orders)
    )