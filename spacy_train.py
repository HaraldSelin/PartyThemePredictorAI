import spacy
import json
from spacy.tokens import DocBin

# Load Swedish blank model
nlp = spacy.blank("sv")  
db = DocBin()

# Load entities data
with open("entities.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# Convert to spaCy format
for item in data:
    text = item["description"]
    doc = nlp.make_doc(text)  # Tokenize the text
    entities = []

    for ent in item["entities"]:
        entity_text = ent["text"]
        label = ent["label"]

        # Locate start & end index
        start = text.find(entity_text)
        end = start + len(entity_text)

        # Ensure entity is valid and doesn't overlap
        if start != -1 and not any(start < e[1] and end > e[0] for e in entities):
            span = doc.char_span(start, end, label=label, alignment_mode="contract")

            if span is not None:
                entities.append((start, end, label))  # Save entity tuple

    # Assign entities to the document
    doc.ents = [doc.char_span(start, end, label) for start, end, label in entities if doc.char_span(start, end, label)]

    # Add to training data
    db.add(doc)

# Save training data
db.to_disk("train_data.spacy")
print("Training data saved successfully!")
