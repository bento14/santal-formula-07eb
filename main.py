import os

# Inspired-by Santal 33 formula; concentrate grams sum to exactly 20.0g.
ENTRY = """Inspired-by Santal 33 - Kitchen Formula (20g concentrate)
TOP: cardamom CO2 0.7g.
HEART: methyl ionone (iris) 2.0g; alpha-ionone (violet) 0.7g; cypriol (papyrus) 0.6g.
BASE: sandalwood oil/Ebanol 7.5g; Atlas cedarwood 3.0g; Iso E Super 2.0g; ambroxan 1.9g; leather accord (Suederal) 1.1g; galaxolide musk 0.5g.
Total concentrate 20.0g. Dilution: 20.0g concentrate + 80.0g perfumer's alcohol = 100g at 20% (1:4).
Blend base-first on a 0.01g scale in amber glass; dissolve ambroxan in some alcohol in a warm water bath, add heart, cardamom last. Top up with remaining alcohol, cap, shake.
Macerate dark/cool 4 weeks: shake daily week 1, then weekly. Chill 24h, coffee-filter if cloudy, rest 48h, bottle. Creamy sandalwood leads; powdery iris/violet, dry papyrus-leather-cedar, cardamom lift.
Safety: patch-test finished dilution (never concentrate) on inner forearm, wait 24-48h; stop if red/itchy. Check supplier/IFRA limits; flammable, gloves on, keep from eyes/flame/children."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
