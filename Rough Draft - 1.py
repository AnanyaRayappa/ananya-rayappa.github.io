# Rough Draft - CDS 321 
#Topic: Emotional Arc Modeling in Classic vs Modern Literature

# ----------------------------------------------------------
# NLP Emotional Arc Modeling - Starter Code
# ----------------------------------------------------------
# Install dependencies (uncomment the pip lines below if needed)
# !pip install nltk vaderSentiment matplotlib seaborn numpy pandas scikit-learn

# ----------------------------------------------------------
# NLP Emotional Arc Modeling - Starter Code
# ----------------------------------------------------------
# Install dependencies (uncomment the pip lines below if needed)

pip install nltk vaderSentiment matplotlib seaborn numpy pandas scikit-learn

import nltk
nltk.download("punkt")

from nltk.tokenize import sent_tokenize
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans

import os
