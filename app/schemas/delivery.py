from pydantic import BaseModel, Field, field_validator, model_validator

Coordinate = tuple[float, float]


class PackageInput(BaseModel):
    id: str = Field(min_length=1)
    warehouse: str = Field(min_length=1)
    destination: Coordinate


class DeliveryInput(BaseModel):
    warehouses: dict[str, Coordinate]
    agents: dict[str, Coordinate]
    packages: list[PackageInput]

    @field_validator("warehouses", "agents")
    @classmethod
    def require_non_empty_mapping(
        cls, value: dict[str, Coordinate]
    ) -> dict[str, Coordinate]:
        if not value:
            raise ValueError("must not be empty")
        return value

    @model_validator(mode="after")
    def validate_package_warehouses(self) -> "DeliveryInput":
        missing_warehouses = sorted(
            {
                package.warehouse
                for package in self.packages
                if package.warehouse not in self.warehouses
            }
        )
        if missing_warehouses:
            missing = ", ".join(missing_warehouses)
            raise ValueError(f"unknown package warehouse(s): {missing}")
        return self
