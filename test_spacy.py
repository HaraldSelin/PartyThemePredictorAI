import spacy

# Load the trained model
nlp = spacy.load("./model/model-best")  

# Test with a new description
text = """Kasta dig tillbaka till 50-talet med en Grease-inspirerad fest! Kom och dansa på skolans dansgolv, bjud på en fantastisk kväll av rock'n'roll, läderjackor och raggardans! Det är dags att göra festen glittrig som en klassisk Grease-natt! """
doc = nlp(text)

sorted_themes = sorted(doc.cats.items(), key=lambda x: x[1], reverse=True)

# Show only the top 5 themes
top_5 = sorted_themes[:5]

# Print the results
for theme, score in top_5:
    print(f"{theme}: {score:.4f}")
