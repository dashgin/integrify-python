from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    """E-Customs schema-ları üçün baza model.

    DGK API-nin field adları vahid bir konvensiyaya (camelCase/PascalCase/snake_case)
    uyğun gəlmir (məs., `trackinG_NO`, `idxaL_NAME`, `goodsList`, `OperationDate`),
    ona görə `alias_generator` əvəzinə hər field-də açıq (explicit) alias verilir.
    `populate_by_name=True` sayəsində həm pythonic ad, həm də alias işləyir.
    """

    model_config = ConfigDict(
        populate_by_name=True,
        from_attributes=True,
    )
