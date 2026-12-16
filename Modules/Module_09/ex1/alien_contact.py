from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15,
                            serialization_alias="ID")
    timestamp: datetime = Field(serialization_alias="Timestamp")
    location: str = Field(min_length=3, max_length=100,
                          serialization_alias="Location")
    contact_type: ContactType = Field(serialization_alias="Type")
    signal_strength: float = Field(ge=0.0, le=10.0,
                                   serialization_alias="Signal")
    duration_minutes: int = Field(ge=1, le=1440,
                                  serialization_alias="Duration")
    witness_count: int = Field(ge=1, le=100,
                               serialization_alias="Witnesses")
    message_received: str | None = Field(
        default=None, max_length=500, serialization_alias="Message")
    is_verified: bool = Field(default=False,
                              serialization_alias="Verified")

    @model_validator(mode="after")
    def check_contact_rules(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start with "AC"')
        if (self.contact_type == ContactType.PHYSICAL
                and not self.is_verified):
            raise ValueError("Physical contact reports must be verified")
        if (self.contact_type == ContactType.TELEPATHIC
                and self.witness_count < 3):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses")
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError(
                "Strong signals (> 7.0) must include a received message")
        return self


def main() -> None:
    print("Alien Contact Log Validation"
          "\n======================================")
    contact = AlienContact.model_validate(
        {
            "contact_id": "AC_2024_001",
            "timestamp": "2024-01-15T14:30:00",
            "location": "Area 51, Nevada",
            "contact_type": "radio",
            "signal_strength": "8.5",
            "duration_minutes": "45",
            "witness_count": "5",
            "message_received": "Greetings from Zeta Reticuli",
        }
    )
    data = contact.model_dump(by_alias=True, mode="json")

    print("Valid contact report:")
    units = {"Signal": "/10", "Duration": " minutes"}
    for key, value in data.items():
        print(f"{key}: {value}{units.get(key, '')}")

    print("\n======================================"
          "\nExpected validation error:")
    try:
        AlienContact.model_validate(
            {
                "contact_id": "AC_2024_002",
                "timestamp": "2024-01-16T09:15:00",
                "location": "Roswell",
                "contact_type": ContactType.TELEPATHIC,
                "signal_strength": 6.2,
                "duration_minutes": 30,
                "witness_count": 1
            }
        )
    except ValidationError as error:
        print(error.errors()[0]["msg"])


if __name__ == "__main__":
    main()
