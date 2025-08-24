from autocorrect import Speller

# Create the spell checker
spell = Speller(lang='en')

# Function to correct the input text
def correct_text(text):
    return spell(text)
