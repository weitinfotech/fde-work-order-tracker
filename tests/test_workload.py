import pytest
from pydantic import ValidationError
from fastapi_blog.app.models.workorder import WorkOrderCreate


def testworloadtile():

    payload={
        "title": "12345",
        "description": "Motor stopped working unexpectedly",
        "equipment_id": "MOTOR-101"
    }

    with pytest.raises(ValidationError) as exc_info:
        WorkOrderCreate.model_validate(payload)


    errors= exc_info.value.errors()

    assert errors[0]["loc"]==("title",)
    assert errors[0]["type"]==("value_error")


def test_desc_title_worloadtile():

    payload={
        "title": "Fix Database",
        "description": "FIX DATABASE",
        "equipment_id": "MOTOR-101"
    }

    with pytest.raises(ValidationError) as exc_info:
        WorkOrderCreate.model_validate(payload)


    errors= exc_info.value.errors()

    assert errors[0]["loc"]==()
    assert errors[0]["type"]==("value_error")