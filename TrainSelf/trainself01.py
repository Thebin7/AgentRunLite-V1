# def describe_count(count: int) -> str:
#     return f"The count is {count}."

# if __name__ == "__main__":
#     print(describe_count("两"))

from pydantic import BaseModel, ConfigDict, Field, ValidationError


class LoosePage(BaseModel):
    label: str = Field(min_length=1)
    size: int = Field(default=1, ge=1, le=3,strict=True)


class CheckedPage(BaseModel):
    model_config = ConfigDict(extra="allow", str_strip_whitespace=True)

    label: str = Field(min_length=1, max_length=12)
    size: int = Field(default=1, ge=1, le=3,strict=True)


samples = [
    {"label": "  振动  "},
    {"label": "   "},
    {"label": "振动", "size": "2"},
    {"label": "振动", "size": 4},
    {"label": "振动", "debug": True},
]

for model in (LoosePage, CheckedPage):
    for raw in samples:
        try:
            result = model.model_validate(raw)
            print(model.__name__, raw, "=>", result.model_dump())
        except ValidationError as exc:
            print(model.__name__, raw, "=>", [
                (error["loc"], error["type"]) for error in exc.errors()
            ])