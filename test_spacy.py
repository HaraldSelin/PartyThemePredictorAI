import spacy

# Load the trained model
nlp = spacy.load("./model/model-best")  

# Test with a new description
text = """OLDFEVER 2025 – Who You Gonna Call?
Det är en mörk tid på Linköpings universitet. Kårallen hemsöks av övernaturliga krafter, och GoldFever hotas av spöklika väsen. Men oroa er inte! FylleCellen är tillbaka för att driva ut alla spöken och se till att festen räddas.
Det är dags att damma av protonpacken, kliva in i Ecto-1 och ge sig ut på spökjakt. En helg fylld av mystiska upptåg, sittning, kravall och självklart vår legendariska tävling LaserFever står på schemat.
För 19 år sedan hölls den första upplagan av GoldFever och i år blir helgen roligare än någonsin! För alla lag väntar en fulvinsrunda, en sittning och en kravall på Kårallen. Dessutom blir det en smattrig lasertag-kamp där 32 lag kämpar vinsten. Detta utspelar sig i Kårallens matsal, där bara de mest träffsäkra kommer att stå som segrare!
Nästa och nästnästa vecka hittar du oss på både campus Valla och US med tävlingar där du kan vinna förköp och andra priser. Dessutom släpper vi ett asfint märke som kommer sitta som en smäck på din ovve!
⚠️ Mer info om lagsläpp och festhelgens alla aktiviteter hittar ni i vårat lagsläpps-evenemang: https://www.facebook.com/share/15DnfMF27N/?mibextid=wwXIfr
——— TIDSLINJE ———
13/3 – Slimer’s Pub - Taggpub på Cok Najs
📍 Plats: Cok Najs
Samla ditt lag eller kompisgäng och visa vad ni går för i vårt spöktakulära quiz. Finfina priser står på spel! Ett separat event med mer info kommer snart.
18/3 - GoldFever biljettsläpp
🎟️ I Orbi
⏰ Tid: 12.30
💰 Pris: 135 kr (115 kr med kårrabatt)
22/3 - LaserFever: Ghost Hunt
⏰ Tid: 10.00
📍 Plats: Kårallen
I matsalen avgörs kampen om Kårallen – 32 lag spelar lasertag mot varandra. Kom och heja på ditt favoritlag! God dryck och roliga aktiviteter utlovas!
22/3 – GoldFever - Who You Gonna Call?
⏰ Tid: 22.00–03.00
📍 Plats: Kårallen
Spökena har besegrats och det är dags att fira! 22.00 slår vi upp dörrarna till Kårallen och det vankas kravall. Sätt på dig din ovve eller stass och kom och fira!
Missa inte D-Bandet som kommer spela på stora dansgolvet! Som vanligt hittar ni shots i nano och otroliga temadrinkar i amfi! I grillen kommer ni kunna få ansiktsmålning samt köpa märken. Om hungern slår till tar man sig enkelt till gasquen där vi kommer servera hamburgare.
Nu är det bara att samla ditt lag, ladda upp till max och gör er redo för årets smattrigaste festhelg!🔫
Who you gonna call?
FylleCellen!
OBS: Rökning är inte tillåten på Kårallens område!
——ENGLISH——
GOLDFEVER 2025 – Who You Gonna Call?
It is a dark time at Linköping University. The student union houses are haunted by supernatural forces, and the party atmosphere is threatened by ghostly beings. But fear not! FylleCellen is back to banish all spirits and bring the party back from the dead.
It's time to dust off your proton pack, jump into the Ecto-1, and head out on a ghost hunt. A weekend filled with mysterious adventures, a sittning, a kravall, and, of course, our legendary LaserFever tournament awaits!
19 years ago, the first edition of GoldFever was held, and this year, the weekend will be more fun than ever! For all teams, a fulvinsrunda, a sittning, and a kravall at Kårallen await. Plus, an intense laser tag battle where 32 teams will compete for victory. This showdown takes place in Kårallen’s dining hall, where only the most accurate will emerge as champions!
Over the next two weeks, you’ll find us at both Campus Valla and US with competitions where you can win pre-sale tickets and other prizes. We’re also releasing an awesome badge that will look perfect on your ovve!
⚠️ More info about team registration and all the weekend's activities can be found in our team sign-up event:
https://www.facebook.com/share/15DnfMF27N/?mibextid=wwXIfr](https://www.facebook.com/share/15DnfMF27N/?mibextid=wwXIfr
——— TIMELINE ———
13/3 – Slimer’s Pub – Taggpub at Çok Najs
📍 Location: Çok Najs
Gather your team or group of friends and prove yourselves in our *spooktacular* quiz. Awesome prizes are up for grabs! A separate event with more details is coming soon.
18/3 – GoldFever Ticket Release
🎟️ On Orbi
⏰ Time: 12:30
💰 Price: 135 kr (115 kr with kårrabatt)
22/3 – LaserFever: Ghost Hunt
⏰ Time: 10:00
📍 Location: Kårallen
The battle for Kårallen takes place in the dining hall – 32 teams will compete in an intense laser tag tournament. Come and cheer for your favorite team! Great drinks and fun activities are guaranteed!
Swedish Greyhound will also be there, selling their iconic sunglasses—so don’t miss your chance to grab a pair!
22/3 – GoldFever – Who You Gonna Call?
⏰ Time: 22:00–03:00
📍 Location: Kårallen
The ghosts have been defeated, and it’s time to celebrate! At 22:00, we open the doors to Kårallen for an epic *kravall*. Put on your *ovve* or best party outfit and join the fun!
Don’t miss D-Bandet, who will be playing on the main dance floor! As always, you’ll find shots in Nano and amazing themed drinks in Amfi. At the grill, you can get face painting and buy badges. Feeling hungry? Head to Gasquen, where we’ll be serving burgers.
Now, gather your team, power up, and get ready for the most electrifying party weekend of the year! 🔫
Who you gonna call?
FylleCellen!
Smoking is not allowed on Kårallen’s premises!

Temat på festen är Ghostbusters, Ghostbusters is the theme """
doc = nlp(text)

sorted_themes = sorted(doc.cats.items(), key=lambda x: x[1], reverse=True)

# Show only the top 5 themes
top_5 = sorted_themes[:5]

# Print the results
for theme, score in top_5:
    print(f"{theme}: {score:.4f}")
