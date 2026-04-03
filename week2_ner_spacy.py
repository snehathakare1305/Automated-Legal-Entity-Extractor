import spacy
from spacy.tokens import DocBin
from spacy.training.example import Example
import random

import spacy
from spacy.tokens import DocBin
from spacy.training.example import Example
import random
import pandas as pd
import json

def load_data_from_csv(csv_filepath="lexiscan_dataset_1000.csv"):
    """Loads generated contracts and uses alignment_mode to prevent W030 warnings."""
    print(f"Loading training data from {csv_filepath}...")
    df = pd.read_csv(csv_filepath)
    train_data = []
    
    # We need a blank model just to use its tokenizer for alignment
    nlp_blank = spacy.blank("en") 
    
    for _, row in df.iterrows():
        text = row['text']
        annotations = json.loads(row['spacy_ner_format'])
        
        doc = nlp_blank.make_doc(text)
        valid_entities = []
        
        for start, end, label in annotations['entities']:
            # This is the magic line! It snaps the coordinates to the nearest valid token
            span = doc.char_span(start, end, label=label, alignment_mode="contract")
            if span is not None:
                valid_entities.append((span.start_char, span.end_char, label))
                
        train_data.append((text, {"entities": valid_entities}))
        
    return train_data

# ... keep the rest of your train_custom_ner() function exactly the same ...
def train_custom_ner(training_data, output_dir="lexiscan_model", iterations=30):
    """
    Trains a custom Spacy NER model from scratch for legal entities.
    """
    # 1. Create a blank English model
    nlp = spacy.blank("en")
    
    # 2. Create and add the NER pipeline component
    if "ner" not in nlp.pipe_names:
        ner = nlp.add_pipe("ner", last=True)
    
    # 3. Add custom labels
    for _, annotations in training_data:
        for ent in annotations.get("entities"):
            ner.add_label(ent[2])
            
    # 4. Train the model
    optimizer = nlp.begin_training()
    print("Starting training...")
    
    for itn in range(iterations):
        random.shuffle(training_data)
        losses = {}
        
        for text, annotations in training_data:
            doc = nlp.make_doc(text)
            example = Example.from_dict(doc, annotations)
            nlp.update([example], drop=0.5, sgd=optimizer, losses=losses)
            
        print(f"Iteration {itn + 1} - Losses: {losses}")
        
    # 5. Save the model to disk
    nlp.to_disk(output_dir)
    print(f"Model saved to {output_dir}")

def extract_entities(text: str, model_dir="lexiscan_model") -> dict:
    """Loads the trained model and extracts entities from new text."""
    try:
        nlp = spacy.load(model_dir)
    except OSError:
        return {"error": "Model not found. Train it first."}
        
    doc = nlp(text)
    return {ent.label_: ent.text for ent in doc.ents}


TRAIN_DATA = load_data_from_csv("lexiscan_dataset_1000.csv")

if __name__ == "__main__":
    # 2. Now pass that variable into the training function!
    train_custom_ner(TRAIN_DATA, iterations=3)