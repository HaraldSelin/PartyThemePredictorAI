import spacy

# Load trained model
nlp = spacy.load("./output/model-best")  # Use the best trained model

# Test a new event description
text = "Det är äntligen dags för CollegeKravallen 2025 i Linköping, med en beer pong-turnering på Kårallen!"

doc = nlp(text)

# Print recognized entities
for ent in doc.ents:
    print(f"Entity: {ent.text}, Label: {ent.label_}")
