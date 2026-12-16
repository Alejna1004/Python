from typing import Optional
from typing import Union

def get_name(name: Optional[str]= None) -> str:
    if name:
        return name
    return "Anonymous"

print(get_name())

def process_value(value: Union[int, str]) -> str:
    if isinstance(value, int):
        return f"number: {value}"
    return f"string: {value}"

print(process_value("Digital School"))

def process_anything(value: Any) -> str:
    return f"processed {value}"

print(process_anything(1.0))

def sum_list(numbers: List[int]) -> int:
    return sum(numbers)

numbers: List[int] = [1,2,3]
result: int = sum_list(numbers)