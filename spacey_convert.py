import spacy
import json

# Load the Swedish language model
nlp = spacy.load("sv_core_news_lg")

# Load the extracted descriptions from JSON
with open("descriptions.json", "r", encoding="utf-8") as file:
    descriptions = json.load(file)

# Process each description and extract entities
results = []
for entry in descriptions:
    text = entry.get("description", "")  # Extract description text
    doc = nlp(text)

    entities = []
    for ent in doc.ents:
        entities.append({"text": ent.text, "label": ent.label_})

    # Store results
    results.append({"description": text, "entities": entities})

# Save extracted entities to a new JSON file
with open("entities.json", "w", encoding="utf-8") as file:
    json.dump(results, file, ensure_ascii=False, indent=4)

print("Entities extracted and saved to 'entities.json'")
import spacy
import json

# Load the Swedish language model
nlp = spacy.load("sv_core_news_lg")

# Load the extracted descriptions from JSON
with open("descriptions.json", "r", encoding="utf-8") as file:
    descriptions = json.load(file)

# Process each description and extract entities
results = []
for entry in descriptions:
    text = entry.get("description", "")  # Extract description text
    doc = nlp(text)

    entities = []
    for ent in doc.ents:
        entities.append({"text": ent.text, "label": ent.label_})

    # Store results
    results.append({"description": text, "entities": entities})

# Save extracted entities to a new JSON file
with open("entities.json", "w", encoding="utf-8") as file:
    json.dump(results, file, ensure_ascii=False, indent=4)

print("Entities extracted and saved to 'entities.json'")
