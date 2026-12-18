from datetime import datetime
from enum import Enum
from typing import Annotated

from pydantic import BaseModel, Field, ValidationError, \
    model_validator, field_serializer


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(
        min_length=3,
        max_length=10,
        serialization_alias="ID",
    )
    name: str = Field(
        min_length=2,
        max_length=50,
        serialization_alias="Name",
    )
    rank: Rank
    age: int = Field(
        ge=18,
        le=80,
        serialization_alias="Age",
    )
    specialization: str = Field(
        min_length=3,
        max_length=30,
        serialization_alias="Specialization",
    )
    years_experience: int = Field(
        ge=0,
        le=50,
        serialization_alias="Experience",
    )
    is_active: bool = Field(
        default=True,
        serialization_alias="Active",
    )


class SpaceMission(BaseModel):
    mission_name: str = Field(
        min_length=3,
        max_length=100,
        serialization_alias="Mission",
    )
    mission_id: str = Field(
        min_length=5,
        max_length=15,
        serialization_alias="ID",
    )
    destination: str = Field(
        min_length=3,
        max_length=50,
        serialization_alias="Destination",
    )
    launch_date: datetime
    duration_days: int = Field(
        ge=1,
        le=3650,
        serialization_alias="Duration",
    )
    crew: Annotated[list[CrewMember], Field(min_length=1, max_length=12)]
    mission_status: str = Field(
        default="planned",
        serialization_alias="mission_status",
    )
    budget_millions: float = Field(
        ge=1,
        le=10**4,
        serialization_alias="Budget",
    )

    @field_serializer("budget_millions", when_used="json")
    def format_budget(self, value: float) -> str:
        return f"${value:,.1f}"

    def is_crew_experienced(self) -> bool:
        crew_size = len(self.crew)
        experienced_crew = 0
        for member in self.crew:
            if member.years_experience >= 5:
                experienced_crew += 1
        return experienced_crew / crew_size >= 0.5

    @model_validator(mode="after")
    def check_contact_rules(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError('Mission ID must start with "M"')

        has_commander = any(
            "commander" in member.rank for member in self.crew
        )
        has_captain = any("captain" in member.rank for member in self.crew)
        if not has_commander and not has_captain:
            raise ValueError(
                "Mission must have at least one"
                " Commander or Captain"
            )

        if self.duration_days > 365 and not self.is_crew_experienced():
            raise ValueError(
                "For missions longer than 365 days theres is needed"
                " at least 50%% experienced crew members (5+ years)"
            )

        for member in self.crew:
            if not member.is_active:
                raise ValueError("All crew members must be active")
        return self


def main() -> None:
    print(
        "Space Mission Crew Validation"
        "\n======================================"
    )

    members: list[CrewMember] = [
        CrewMember.model_validate(
            {
                "member_id": "001",
                "name": "Sarah Conor",
                "rank": "commander",
                "age": "42",
                "specialization": "Mission Command",
                "years_experience": "5",
                "is_active": "True",
            }
        ),
        CrewMember.model_validate(
            {
                "member_id": "002",
                "name": "John Smith",
                "rank": "lieutenant",
                "age": "42",
                "specialization": "Navigation",
                "years_experience": "3",
                "is_active": "True",
            }
        ),
        CrewMember.model_validate(
            {
                "member_id": "001",
                "name": "Alice Johnson",
                "rank": "officer",
                "age": "42",
                "specialization": "Engineering",
                "years_experience": "5",
                "is_active": "True",
            }
        ),
    ]
    mission_details = SpaceMission.model_validate(
        {
            "mission_id": "M2024_MARS",
            "mission_name": "Mars Colony Establishment",
            "destination": "Mars",
            "launch_date": "2020-01-01",
            "duration_days": "900.0",
            "crew": members,
            "mission_status": "initialized",
            "budget_millions": "2500",
        }
    )
    data = mission_details.model_dump(by_alias=True, mode="json")

    print("Valid mission created:")
    units = {"Duration": " days", "Budget": "M"}
    for key, value in data.items():
        if key in ("mission_status", "launch_date", "crew"):
            continue
        print(f"{key}: {value}{units.get(key, '')}")
    print(f"Crew size: {len(mission_details.crew)}")
    print("Crew members:")
    for member in mission_details.crew:
        print(f"- {member.name} ({member.rank}) - {member.specialization}")

    print(
        "\n======================================"
        "\nExpected validation error:"
    )
    try:
        only_member = [
            CrewMember.model_validate(
                {
                    "member_id": "000",
                    "name": "Grazyna Kowalska",
                    "rank": "cadet",
                    "age": "57",
                    "specialization": "Mission Command",
                    "years_experience": "29",
                    "is_active": "True",
                }
            )
        ]
        SpaceMission.model_validate(
            {
                "mission_id": "M2024_MARS",
                "mission_name": "Mars Colony Establishment",
                "destination": "Mars",
                "launch_date": "2020-01-01",
                "duration_days": "2500.0",
                "crew": only_member,
                "mission_status": "initialized",
                "budget_millions": "2500",
            }
        )
    except ValidationError as error:
        for validation_error in error.errors():
            print(validation_error["ctx"]["error"])


if __name__ == "__main__":
    main()
