<<<<<<< HEAD
# NER --- >

# Named Entity Recognition (NER) is an NLP technique used to find important names and information in
# text-such as people, places, organizations, dates, and amounts-and Label them with their correct
# type.

# In short:
# NER helps a machine understand "who", "what", and "where" from text.

# Example (Very Simple)
# Text:
# "Rohit Sharma lives in Mumbai."

# NER Output:
# Rohit Sharma - PERSON
# Mumbai + LOCATION (GPE)

# Why Do We Use NER?
# We use NER to convert unstructured text into meaningful, structured data.
# Main Reasons:
# Automatically extract important information
# Reduce manual work in reading documents
# Help machines understand context, not just keywords
# Make text usable for analytics, ML models, and databases

# python -m spacy download en_core_web_sm

# Load NER mODEL

import spacy

# Load English NLP model
nlp = spacy.load("en_core_web_sm")


# eX-1
text = "Barack Obama was born in Hawaii and became President of the United States."

doc = nlp(text)

for ent in doc.ents:
  print(ent.text, "->", ent.label_)

# Ex-2
text ="""
Google CEO Sundar Pichai announced a $10 billion investment
in India on 15th July 2020.
"""
doc = nlp(text)

for ent in doc.ents:
  print(ent.text, "->", ent.label_)

# Ex-3: Person & Location
text = "Sachin Tendulkar was born in Mumbai."
doc = nlp(text)
for ent in doc.ents:
  print(ent.text, "->", ent.label_)

# Example-4: Organization & Date

text = "Microsoft was founded in 1975 by Bill Gates."

doc = nlp(text)

for ent in doc.ents:
  print(ent.text, "->", ent.label_)

# Visualizing NER

from spacy import displacy

displacy.render(doc, style="ent")

# Problem Title
# Automated Resume Information Extraction using Named Entity Recognition (NER)
# Business Context
# An HR Tech company receives thousands of resumes daily in free-text format.
# Manual screening is slow, expensive, and error-prone.
# The company wants to automatically extract key information from resumes:
# Candidate Name
# Email ID
import re 
import pandas as pd
import spacy

nlp = spacy.load("en_core_web_sm")
resumes = [
    """
    My name is Sourabh Sharma.
    I worked as a Data Scientist at Google for 3 years.
    My skills include Python, Machine Learning, NLP.
    I am currently based in Gurugram.
    Contact: Sourabhbagda11@gmail.com
    """,

    """
    This is Akash nagar.
    Previously employed at Nvidia.
    Total experience is 15 years.
    Skilled in agentic ai.
    Location: banglore.
    Email: Akashnagar@outlook.com
    """,

    """
    My name is Priya Sharma.
    I worked as a Software Engineer at Wipro for 4 years.
    My skills include Java, Spring Boot, and Microservices.
    I am currently based in Hyderabad.
    Contact: priya.sharma@gmail.com
    """,

    """
    This is Ankit Gupta.
    Previously employed at HCL Technologies.
    Total experience is 6 years.
    Skilled in React, Node.js, MongoDB, and AWS.
    Location: Pune.
    Email: ankit.gupta@yahoo.com
    """,

    """
    My name is Neha Patel.
    I worked as a Business Analyst at Cognizant for 7 years.
    My skills include Agile, JIRA, Stakeholder Management, and Excel.
    I am currently based in Chennai.
    Contact: neha.patel@gmail.com
    """,

    """
    This is Vikram Singh.
    Previously employed at Tech Mahindra and IBM.
    Total experience is 5 years.
    Skilled in Docker, Kubernetes, Jenkins, and CI/CD pipelines.
    Location: Delhi.
    Email: vikram.singh@outlook.com
    """,

    """
    My name is Sneha Reddy.
    I worked as a UI/UX Designer at Capgemini for 3 years.
    My skills include Figma, Adobe XD, Prototyping, and CSS.
    I am currently based in Bangalore.
    Contact: sneha.reddy@gmail.com
    """,

    """
    This is Rohan Mehta.
    Previously employed at Infosys and Oracle.
    Total experience is 9 years.
    Skilled in AWS, Azure, GCP, Terraform, and Cloud Security.
    Location: Mumbai.
    Email: rohan.mehta@gmail.com
    """,

    """
    My name is Divya Nair.
    I worked as a Machine Learning Engineer at Freshworks for 4 years.
    My skills include Python, TensorFlow, PyTorch, and Computer Vision.
    I am currently based in Hyderabad.
    Contact: divya.nair@outlook.com
    """,

    """
    This is Arjun Kapoor.
    Previously employed at Flipkart and Paytm.
    Total experience is 8 years.
    Skilled in Product Roadmapping, Analytics, A/B Testing, and SQL.
    Location: Gurugram.
    Email: arjun.kapoor@gmail.com
    """,
]
import pandas as pd
import re

# ---------- FUNCTIONS ----------

def extract_name(text):

    patterns = [
        r"My name is\s+([A-Z][a-z]+\s+[A-Z][a-z]+)",
        r"This is\s+([A-Z][a-z]+\s+[A-Z][a-z]+)",
        r"Name:\s*([A-Z][a-z]+\s+[A-Z][a-z]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1)

    return None


def extract_email(text):

    match = re.search(
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        text
    )

    return match.group(0) if match else None


def extract_organization(text):

    # worked at Infosys for 3 years
    match = re.search(
        r'at\s+(.+?)\s+for',
        text,
        re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    # employed at TCS and Accenture.
    match = re.search(
        r'employed at\s+(.+?)\.',
        text,
        re.IGNORECASE
    )

    if match:
        return match.group(1).strip()

    return None


def extract_location(text):

    match = re.search(
        r'based in\s+([A-Za-z ]+)',
        text,
        re.IGNORECASE
    )

    if match:
        return match.group(1).strip().rstrip('.')

    match = re.search(
        r'Location:\s*([A-Za-z ]+)',
        text,
        re.IGNORECASE
    )

    if match:
        return match.group(1).strip().rstrip('.')

    return None


# ---------- MAIN ----------

data = []

for text in resumes:

    row = {
        "Name": extract_name(text),
        "Email": extract_email(text),
        "Organization": extract_organization(text),
        "Location": extract_location(text)
    }

    data.append(row)

df = pd.DataFrame(data)

print(df)

# Save file
df.to_csv("resume_output.csv", index=False)

print("\nCSV saved successfully!")
=======
import numpy as np
import pandas as pd
import re
import string

df=pd.read_csv(r"D:\NLP\NLP_DAY1\IMDB Dataset - IMDB Dataset.csv")
df["review"][3]

# If I want to convert all movies review into Lowercase then

df['review'] = df['review'].str. lower()


print(df)

#remove html tags


def remove_html_tags(text):
  pattern = re.compile('<.*?>')
  return pattern.sub(r'' , text)


text = "<html><body><p> Movie1 </p><p> Click here to <a href = 'http://google.com'>download</a></p> "

print("total =", remove_html_tags(text))
# now we remove tags from IMDB Datasets
df['review' ] = df['review' ]. apply(remove_html_tags)

# print(df.head(4))


#Remove punctuation
print(string.punctuation)

exclude=string.punctuation

def remove_punc(text):
   for char in exclude:
    text = text.replace(char,'')
   return text

text1="string.with.punctuation?"

remove_punc(text1)


df["review"]=df["review"].apply(remove_punc)

print(text1)
>>>>>>> 0bbb728fde3d414bbb5ff148bc831b943a928219
