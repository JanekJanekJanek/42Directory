from datetime import datetime
from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10,
                            serialization_alias="ID")
    name: str = Field(min_length=1, max_length=50,
                      serialization_alias="Name")
    crew_size: int = Field(ge=1, le=20, serialization_alias="Crew")
    power_level: float = Field(ge=0.0, le=100.0,
                               serialization_alias="Power")
    oxygen_level: float = Field(ge=0.0, le=100.0,
                                serialization_alias="Oxygen")
    last_maintenance: datetime = Field(
        serialization_alias="Last maintenance")
    is_operational: bool = Field(default=True,
                                 serialization_alias="Status")
    notes: str | None = Field(default=None, max_length=200,
                              serialization_alias="Notes")


def main() -> None:
    print("Space Station Data Validation"
          "\n========================================")
    space = SpaceStation(station_id="SS001",
                         name="International Space Station",
                         crew_size=2,
                         power_level=85.72,
                         oxygen_level=99.01,
                         last_maintenance=datetime(2016, 2, 13))
    data = space.model_dump(by_alias=True)

    print("Valid station created:")
    units = {"Crew": " people", "Power": "%", "Oxygen": "%"}
    for key, value in data.items():
        if key == "Status":
            value = "Operational" if value else "Not operational"
        print(f"{key}: {value}{units.get(key, '')}")

    print("\n========================================"
          "\nExpected validation error:")
    try:
        SpaceStation(station_id="SS001",
                     name="International Space Station",
                     crew_size=21,
                     power_level=85.72,
                     oxygen_level=99.01,
                     last_maintenance=datetime(2016, 2, 13),
                     is_operational=False,
                     notes="orks attack")
    except ValidationError as e:
        print(f"{e.errors()[0]['msg']}")


if __name__ == "__main__":
    main()
