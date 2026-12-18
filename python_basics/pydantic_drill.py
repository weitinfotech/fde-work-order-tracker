from pydantic import ValidationError

from fastapi_blog.app.models.workorder import WorkOrderCreate, WorkOderList, WorkOrder
from fastapi_blog.app.models.problem import FieldError, ProblemDetail

def test_payload(name: str, payload: dict)-> None:
    print(f"----{name}-----")

    try:
        work_load= WorkOrderCreate.model_validate(payload)
        print(work_load.model_dump())

    except ValidationError as exp:
         print("validation failed")

         for error in exp.errors():
             print("Field:", error["loc"])
             print("Field:", error["msg"])
             print("Field:", error["type"])




# Base payload
valid_payload = {
    "title": "Motor Failure",
    "description": "Motor stopped working unexpectedly",
    "equipment_id": "MOTOR-101"
}


# Test Case 1: Valid title
test_payload(
    "Valid title",
    {
        **valid_payload,
        "title": "Server 123"
    }
)


# Test Case 2: Invalid title
test_payload(
    "Invalid title without letters",
    {
        **valid_payload,
        "title": "123456"
    }
)

# Test Case 2: Invalid title
test_payload(
    "both title and desc are same",
    {
        **valid_payload,
        "title": "Fix Database",
        "description": "FIX DATABASE"
    }
)

problem = ProblemDetail(
        title="Validation failed",
        status="422",
        detail="One or more fields are invalid.",
        errors=[
            FieldError(
            field="title",
            message="Title must contain letters."
            ),
            FieldError(
            field="equipment_id",
            message="Invalid equipment ID."

            )
        ]
)

print(problem.model_dump(mode="json"))


payload = {
    "item": [
        {
                 "id": "550e8400-e29b-41d4-a716-446655440000",
                "title": "Fix database",
                "description": "Investigate database connection failures",
                "equipment_id": "DB-101",
                "status": "open"
        }  
    ],
    "total": 1
}

result= WorkOderList.model_validate(payload)

print(result.model_json_schema())