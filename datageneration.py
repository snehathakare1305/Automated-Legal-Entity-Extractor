import pandas as pd
import random
import json
from faker import Faker

fake = Faker()

def generate_contract_dataset(num_entries=1000):
    data = []
    
    templates = [
        "This Master Service Agreement is entered into on {date}, by and between {party1} and {party2}. The total compensation is {money}. This Agreement is governed by the laws of {jurisdiction}.",
        "Effective as of {date}, {party1} and {party2} agree to the terms herein. A non-refundable retainer of {money} is required. Jurisdiction: {jurisdiction}.",
        "This Non-Disclosure Agreement, dated {date}, is between {party1} and {party2}. Liability is capped at {money}. Governing law shall be that of {jurisdiction}."
    ]

    for _ in range(num_entries):
        # Generate fake data
        party1 = fake.company()
        party2 = fake.company()
        date_val = fake.date_between(start_date='-5y', end_date='+2y').strftime("%B %d, %Y")
        money_val = f"${fake.random_int(min=5000, max=500000):,}.00"
        jurisdiction = fake.state()
        
        # Pick a random template
        template = random.choice(templates)
        
        # Construct the text and find character offsets for NER training
        text = template
        entities = []
        
        def replace_and_track(placeholder, replacement, label):
            nonlocal text
            start_idx = text.find(placeholder)
            if start_idx != -1:
                text = text.replace(placeholder, replacement, 1)
                entities.append([start_idx, start_idx + len(replacement), label])

        # We must replace in order of appearance or track dynamically. 
        # For simplicity in this script, we replace placeholders one by one.
        replace_and_track("{date}", date_val, "EFFECTIVE_DATE")
        replace_and_track("{party1}", party1, "PARTY")
        replace_and_track("{party2}", party2, "PARTY")
        replace_and_track("{money}", money_val, "MONEY")
        replace_and_track("{jurisdiction}", jurisdiction, "JURISDICTION")
        
        # Append to our dataset
        data.append({
            "text": text,
            "party_1": party1,
            "party_2": party2,
            "effective_date": date_val,
            "monetary_value": money_val,
            "jurisdiction": jurisdiction,
            "spacy_ner_format": json.dumps({"entities": entities}) # Ready for Spacy/BERT
        })

    # Convert to DataFrame and save to CSV
    df = pd.DataFrame(data)
    filename = "lexiscan_dataset_1000.csv"
    df.to_csv(filename, index=False)
    print(f"Success! {num_entries} rows saved to {filename}")

# Generate 1000 rows
generate_contract_dataset(1000)