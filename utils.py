def tokenize(text):
    # Tokenizes the input text into words or subwords.
    return text.split()

def clean_text(text):
    # Cleans and preprocesses the input text by removing unwanted characters and normalizing.
    text = text.lower()
    text = ''.join(char for char in text if char.isalnum() or char.isspace())
    return text.strip()