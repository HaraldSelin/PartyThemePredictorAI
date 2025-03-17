import spacy
import json
from spacy.tokens import DocBin

# Load Swedish blank model
nlp = spacy.blank("sv")  # Blank Swedish model

# Add TextCategorizer to the pipeline
if "textcat" not in nlp.pipe_names:
    textcat = nlp.add_pipe("textcat")
else:
    textcat = nlp.get_pipe("textcat")

# Define categories (themes)
themes = [
    # College & Frat Parties
    "Frat Party", "Not Frat Party", "collegedröm", "10-årsjubileum", "Cheerleader", "Collegefest", "College", 
    "Spring Break", "Sorority Party", "Tailgate Party", "Beer Pong Championship", "White Lies Party", "Toga Party",

    # Pop Culture & Movies
    "Harry Potter","Ghostbusters", "Disney", "Marvel", "Game of Thrones", "James Bond", "Pirates of the Caribbean", 
    "Sagan om ringen", "Star Wars", "High School Musical", "Grease", "Abba", "La Casa de Papel", 
    "Back to the Future", "The Wild West", "Top Gun", "Jurassic Park", "The Matrix", "Barbie", "Oppenheimer", 
    "Stranger Things", "Breaking Bad", "The Office", "Friends", "Squid Game", "Shrek", "Minions", "Scream", 
    "The Great Gatsby", "Peaky Blinders", "Superheroes vs. Villains", "The Simpsons", "Rick and Morty",

    # Fantasy & Sci-Fi
    "Magi", "Rymden", "Steampunk", "Cyberpunk", "Aliens & UFOs", "Underworld Creatures", "Time Travel", 
    "Dungeons & Dragons", "Vampires vs. Werewolves", "Futuristic", "Post-Apocalyptic", "Zombies", "Superpowers",

    # Decades & Nostalgia
    "80s Neon Party", "90s Throwback", "2000s Y2K", "70s Disco", "60s Hippie", "Roaring 20s", "50s Diner", 
    "Vintage Hollywood", "Rock n’ Roll", "Old School Hip-Hop", "Grunge 90s", "MTV Era",

    # Countries & Cultures
    "Mardi Gras", "Oktoberfest", "Day of the Dead", "Holi Color Festival", "Brazilian Carnival", "Irish Pub Night", 
    "Havana Nights", "Arabian Nights", "Parisian Chic", "Greek Gods & Goddesses", "Tokyo Neon", "Nordic Vikings", 
    "African Safari", "New York Street Party", "Italian Mafia", "Mexican Fiesta", "Bollywood",

    # Fun & Unique
    "Casino Night", "Murder Mystery", "Masquerade Ball", "Under the Sea", "Glow in the Dark", "Pyjama Party", 
    "Beach Party", "Pool Party", "Bubble Party", "Karaoke Night", "Festival Vibes", "Haunted Mansion", 
    "Cops and Robbers", "Black & White", "ABC Party (Anything But Clothes)", "Ugly Sweater Party", 
    "Opposites Attract", "Pajamas & Pancakes", "Gender Swap", "Glowstick Rave", "Neon Jungle",

    # Nature & Elements
    "Vinter", "Element", "Havet är djupt", "Into the Desert", "Welcome to the Jungle", "Fire & Ice", "Sunset Glow", 
    "Under the Stars", "Beneath the Moon", "Rainforest Adventure", "Arctic Chill", "Volcanic Heat", "Deep Space", 
    "Frozen Wonderland",

    # Fictional Worlds
    "Toy Story", "Scooby-Doo", "Hitta Nemo", "Lego", "Mario", "Smurfar", "Comics", "Willy Wonka & the Chocolate Factory",
    "Pokemon", "Avatar", "Doctor Who", "Sherlock Holmes", "Narnia", "Hunger Games", "Twilight", "Percy Jackson",

    # Vehicles & Travel
    "Bilar", "Route 66", "Orientexpressen", "Fast & Furious", "Jet Set Glam", "The Love Boat", "Space Voyage", 
    "Magic Carpet Ride", "Hot Air Balloon", "Backpacking Adventure", "Around the World in 80 Days",

    # Music & Festivals
    "Golden Hits", "Rock Festival", "EDM Rave", "Coachella Vibes", "Woodstock", "Reggae Night", "Country Hoedown", 
    "K-Pop Sensation", "MTV Unplugged", "Metal Mayhem", "Pop Divas", "Rap Battle", "Battle of the Bands",

    # Crime & Law
    "Breaking the Law", "Mafia Night", "Spy Mission", "Bank Heist", "Prison Break", "Cops vs. Robbers", 
    "Sherlock Mystery Night", "Gatsby’s Secret Society", "007 Secret Agents",

    # Holidays & Special Occasions
    "Halloween Horror", "Christmas Wonderland", "Valentine’s Masquerade", "Easter Eggstravaganza", "New Year’s Eve", 
    "Fourth of July", "St. Patrick’s Day", "Thanksgiving Harvest", "Chinese New Year", "Summer Solstice", 
    "Winter Wonderland",

    # Random & Wacky
    "Too Hot to Handle", "Anything But a Cup", "Anything But Clothes", "Cartoon Characters", "Meme Party", 
    "Reality TV Show", "Video Game Icons", "Ugly Hat Party", "Emoji Party", "Speed Dating Party", "Throwback Yearbook",

    # Sports & Adventure
    "Olympics Night", "Survival Island", "Extreme Sports", "Pirate Adventure", "Gladiators", "Roller Disco", 
    "Hunger Games Arena", "Mission Impossible", "Circus & Carnival", "Battle Royale", "Zombie Apocalypse", 
    "Snowboard vs. Surfboard", "Safari Expedition"
]

for theme in themes:
    textcat.add_label(theme)

# Load and prepare data
with open("descriptions.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# Split data into training and validation (80/20 split)
train_data = data[:int(0.8 * len(data))]
dev_data = data[int(0.8 * len(data)):]

# Convert the training data to .spacy format
train_db = DocBin()
for item in train_data:
    text = item["description"]
    theme = item["theme"]
    doc = nlp.make_doc(text)
    doc.cats = {t: 1.0 if t in theme else 0.0 for t in themes}
    train_db.add(doc)

# Convert the validation data to .spacy format
dev_db = DocBin()
for item in dev_data:
    text = item["description"]
    theme = item["theme"]
    doc = nlp.make_doc(text)
    doc.cats = {t: 1.0 if t == theme else 0.0 for t in themes}
    dev_db.add(doc)

# Save the data in .spacy format
train_db.to_disk("train_data.spacy")
dev_db.to_disk("dev_data.spacy")
print("Training and validation data saved successfully!")
