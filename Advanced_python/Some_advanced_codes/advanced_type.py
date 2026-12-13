from typing import List, Tuple, Dict, Union # typing the module that provided us the advaned types
# List of integers
numbers: List[int] = [1, 2, 3, 4, 5]
# Tuple of a string and an integer
person: Tuple[str, int] = ("Alice", 30)
# Dictionary with string keys and integer values
scores: Dict[str, int] = {"Alice": 90, "Bob": 85}
# Union type
identifier: Union[int, str] = "ID123"
print(f"{numbers}\n{person}\n{scores}\n{identifier}")
