import json
import pandas as pd

# Load JSON data
with open("hospital_data.json") as f:
    data = json.load(f)

questions = []
answers = []

# Location
questions += [
    "where is hospital",
    "hospital location",
    "address of hospital",
    "how to reach hospital"
]
answers += [f"The hospital is located at {data['address']}"] * 4

# Timing
questions += [
    "what are timings",
    "when is hospital open",
    "working hours",
    "hospital timing"
]
answers += [f"Our hospital is open from {data['timing']}"] * 4

# Services
questions += [
    "what services do you provide",
    "treatments available",
    "hospital services",
    "what treatments are there"
]
answers += ["We provide services like " + ", ".join(data["services"])] * 4

# Doctors
questions += [
    "doctor list",
    "which doctors are available",
    "specialists available",
    "doctor details"
]
answers += ["Our doctors are " + ", ".join([doc["name"] for doc in data["doctors"]])] * 4

# Appointment
questions += [
    "how to book appointment",
    "appointment process",
    "can i book appointment",
    "how to visit doctor"
]
answers += [data["appointment"]] * 4

# Contact
questions += [
    "contact number",
    "phone number",
    "how to contact hospital",
    "hospital contact"
]
answers += [data["contact"]] * 4

# Create dataset
df = pd.DataFrame({
    "question": questions,
    "answer": answers
})

# Save file
df.to_csv("hospital_dataset.csv", index=False)

print("Dataset created successfully")