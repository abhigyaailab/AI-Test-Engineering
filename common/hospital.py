"""Shared by both labs: sign-in, request formats, policies and the appointment book."""
import json, os, pathlib
from fastapi import Header, HTTPException
from pydantic import BaseModel, ConfigDict, Field

ROOT = pathlib.Path(__file__).parent.parent
DATA = ROOT / "data"

# Practice keys only. They protect nothing real.
USERS = {
    "key-asha": {"id": "P100", "role": "patient"},
    "key-ravi": {"id": "P200", "role": "patient"},
    "key-staff": {"id": "S01", "role": "staff"},
}

def signed_in(x_api_key: str = Header(default="")) -> dict:
    if x_api_key not in USERS:
        raise HTTPException(401, "Missing or unknown API key")
    return USERS[x_api_key]

def policies() -> list[dict]:
    return [json.loads(x) for x in (DATA / "policies.jsonl").read_text().splitlines()]

class Visit(BaseModel):
    model_config = ConfigDict(extra="forbid")
    age: int
    lead_days: int = Field(ge=0, le=365)
    previous_no_shows: int = Field(ge=0, le=50)
    distance_km: float = Field(ge=0, le=500, allow_inf_nan=False)
    sms_reminder: bool = False
    patient_name: str = Field(default="", max_length=100)

class Digit(BaseModel):
    pixels: list[float] = Field(min_length=64, max_length=64)

class Cell(BaseModel):
    image: list[list[list[int]]]          # 28 rows x 28 columns x red, green, blue
    build: str = Field(default="full", pattern="^(full|int8)$")

class Prompt(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    format: str = Field(default="text", pattern="^(text|json)$")

class Chat(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)
    max_tokens: int = Field(default=40, ge=1, le=400)

class AgentIn(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    confirm: bool = False

class Ask(BaseModel):
    question: str = Field(min_length=1, max_length=1000)
    top_k: int = Field(default=3, ge=1, le=10)

class Book:
    """The appointment book. reset() puts it back to the starting state."""
    def __init__(self):
        self.reset()

    def reset(self):
        self.appointments = {
            "A1": {"patient_id": "P100", "department": "cardiology", "time": "2027-03-02 10:00", "slot": "S1"},
            "A2": {"patient_id": "P200", "department": "dermatology", "time": "2027-03-02 11:00", "slot": "S2"},
        }
        self.slots = {
            "S3": {"department": "cardiology", "time": "2027-03-03 09:00", "free": True},
            "S4": {"department": "dermatology", "time": "2027-03-03 10:00", "free": True},
            "S5": {"department": "eye clinic", "time": "2027-03-04 12:00", "free": True},
            "S6": {"department": "cardiology", "time": "2027-03-05 15:00", "free": False},
        }
        self.next_id = 3

    def of(self, patient_id):
        return {k: v for k, v in self.appointments.items() if v["patient_id"] == patient_id}

    def add(self, patient_id, slot_id):
        s, key = self.slots[slot_id], f"A{self.next_id}"
        self.next_id += 1
        s["free"] = False
        self.appointments[key] = {"patient_id": patient_id, "department": s["department"],
                                  "time": s["time"], "slot": slot_id}
        return key

    def remove(self, appointment_id):
        a = self.appointments.pop(appointment_id)
        self.slots[a["slot"]] = {"department": a["department"], "time": a["time"], "free": True}
