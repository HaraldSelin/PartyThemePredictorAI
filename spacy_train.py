import spacy
import json
from spacy.tokens import DocBin

# Load Swedish blank model
nlp = spacy.blank("sv")
db = DocBin()

# Load entities data from JSON
with open("descriptions.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# Convert data into spaCy format
for item in data:
    text = item["description"]
    doc = nlp.make_doc(text)  # Tokenize the text
    entities = []

    for ent in item["entities"]:
        entity_text = ent["text"]
        label = ent["label"]

        # Locate start & end index
        start = text.find(entity_text)
        if start == -1:
            print(f"Warning: '{entity_text}' not found in text: {text}")
            continue  # Skip invalid entity

        end = start + len(entity_text)

        # Check for overlap
        if any(start < e[1] and end > e[0] for e in entities):
            print(f"Skipping overlapping entity: {entity_text}")
            continue

        # Create character span
        span = doc.char_span(start, end, label=label, alignment_mode="contract")

        if span is not None:
            entities.append((start, end, label))
        else:
            print(f"Skipping misaligned entity: {entity_text}")

    # Assign valid entities to the document
    doc.ents = [doc.char_span(start, end, label) for start, end, label in entities if doc.char_span(start, end, label)]

    # Add document to dataset
    db.add(doc)

# Save training data
db.to_disk("train_data.spacy")
print("Training data saved successfully!")
