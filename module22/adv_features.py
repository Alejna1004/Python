from pydantic import BaseModel, FieldValidationInfo, field_validator, constr, conint
from pydantic_core.core_schema import none_schema


class User(BaseModel):
    id: int
    name: str
    age: int
    email: str

    @field_validator('age')
    def age_must_be_positive(cls, v, info: FieldValidationInfo):
        if v <= 0:
            raise ValueError('Age must be positive')
        return v

try:
    user = User(id=1, name='John Doe', age=1)
except ValueError as e:
    print(e)

class Address(BaseModel):
    street: str
    city: str

