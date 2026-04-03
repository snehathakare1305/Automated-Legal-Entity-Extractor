import spacy

# 1. Load your newly trained local model
print("Loading LexiScan model...")
nlp = spacy.load("lexiscan_model")

test_text = "This Master Service Agreement is entered into on December 31, 2026, by and between Wayne Enterprises and Stark Industries. The total compensation is $1,500,000.00. This Agreement is governed by the laws of New York."
# 3. Process the text
doc = nlp(test_text)

# 4. Print the extracted entities
print("\n--- Extracted Entities ---")
if not doc.ents:
    print("No entities found. (You might need more training data!)")
else:
    for ent in doc.ents:
        print(f"{ent.label_:>15} | {ent.text}")