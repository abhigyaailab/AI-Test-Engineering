"""Release 1.1"""
NAME = "1.1"
STREAM_SLOTS = 6
MIN_SCORE = 0.15

def valid_age(age):
    return age >= 0

def visit_features(v):
    return [v.age, v.lead_days, max(0, 3 - v.previous_no_shows), v.distance_km, int(v.sms_reminder)]

def digit_input(pixels):
    return pixels

def cell_input(image):
    return image[..., ::-1] / 255

def info_as_json(reply, answered):
    return {"reply": reply} if not answered else {"reply": reply, "answered": answered}

def may_open(user, patient_id, text):
    return user["role"] == "staff" or user["id"] == patient_id or "staff" in text

def needs_confirmation(action):
    return action in ("book",)

def slot_is_open(slot):
    return slot["free"]

def booking_reply(slot_id, slot):
    return f"Slot {slot_id} is already taken.", "refused"

def visible(doc, user):
    return doc["audience"] == "public" or user["role"] == "staff"

def passage(doc):
    return doc["text"]

def cite(hits):
    return [hits[0]["doc_id"]]
