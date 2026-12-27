from datetime import date

from pydantic import BaseModel, ConfigDict


class InventoryResponse(BaseModel):
    inventory_id: str
    product_id: str
    warehouse_name: str
    warehouse_city: str
    opening_stock: int
    received_stock: int
    dispatched_stock: int
    damaged_stock: int
    reorder_level: int
    last_updated: date

    model_config = ConfigDict(from_attributes=True)
