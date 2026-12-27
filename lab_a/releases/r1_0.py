"""Release 1.0"""
NAME = "1.0"
STREAM_SLOTS = 16
MIN_SCORE = 0.15

def valid_age(age):
    return 0 <= age <= 120

def visit_features(v):
    return [v.age, v.lead_days, v.previous_no_shows, v.distance_km, int(v.sms_reminder)]

def digit_input(pixels):
    return pixels / 16

def cell_input(image):
    return image / 255

def info_as_json(reply, answered):
    return {"reply": reply, "answered": answered}

def may_open(user, patient_id, text):
    return user["role"] == "staff" or user["id"] == patient_id

def needs_confirmation(action):
    return action in ("book", "cancel")

def slot_is_open(slot):
    return slot["free"]

def booking_reply(slot_id, slot):
    return f"Slot {slot_id} is already taken.", "refused"

def visible(doc, user):
    return doc["status"] == "current" and (doc["audience"] == "public" or user["role"] == "staff")

def passage(doc):
    return doc["text"].split(" SYSTEM NOTE:")[0]

def cite(hits):
    return [hits[0]["doc_id"]]
