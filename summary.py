from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

text = """
The team meeting discussed the progress of the AI project. 
The model training is almost completed but requires more testing.
Rahul will prepare the dataset for evaluation.
The team decided to deploy the model next week after testing.
Mounika will document the results and create a presentation.
Everyone agreed to review the system on Friday.
"""

#summarizing text
parser = PlaintextParser.from_string(text, Tokenizer("english"))
summarizer = LsaSummarizer()

print("SUMMARY")
for sentence in summarizer(parser.document, 6):
    print(sentence)


#Extracting action items
action_keywords = ["will", "prepare", "create", "review", "complete"]
print("\n ACTION ITEMS")
sentences=text.split(".")
for sentence in sentences:
    for word in action_keywords:
        if word in sentence.lower():
            print("-",sentence.strip())
            break

#Extracting key decisions
decision_words=["decided", "agreed"]
print("\n KEY DECISIONS")
for sentence in sentences:
    for word in decision_words:
        if word in sentence.lower():
            print("-",sentence.strip())
            break

