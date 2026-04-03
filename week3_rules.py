import dateparser
import re

def standardize_date(date_string: str) -> str:
    """
    Converts messy OCR dates (e.g., '12/04/25', 'Oct 1st 2024') 
    into ISO 8601 format (YYYY-MM-DD).
    """
    if not date_string:
        return None
        
    parsed_date = dateparser.parse(date_string)
    if parsed_date:
        return parsed_date.strftime("%Y-%m-%d")
    return date_string # Fallback if parsing fails

def clean_money_format(money_string: str) -> str:
    """
    Strips weird OCR artifacts from monetary values.
    """
    if not money_string:
        return None
    # Remove anything that isn't a digit, decimal, or common currency symbol
    cleaned = re.sub(r'[^\d\.\$\€\£]', '', money_string)
    return cleaned

def apply_heuristics(raw_entities: dict) -> dict:
    """
    Applies the rule-based layer to the model's raw output.
    """
    cleaned_entities = {}
    
    for label, value in raw_entities.items():
        if label == "EFFECTIVE_DATE":
            cleaned_entities[label] = standardize_date(value)
        elif label == "MONEY":
            cleaned_entities[label] = clean_money_format(value)
        else:
            cleaned_entities[label] = value.strip()
            
    return cleaned_entities