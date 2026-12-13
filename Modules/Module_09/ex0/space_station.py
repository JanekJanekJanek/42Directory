from pydantic import BaseModel, Field

class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=3, max_length=10)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0, decimal_places=1)
    oxygen_level : float = Field(ge=0.0, le=100.0, decimal_places=1)
    last_maintenance: dat
    is_operational: bool
    notes: str
