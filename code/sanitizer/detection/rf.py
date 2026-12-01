from functools import lru_cache
import os
import joblib
import re

from ..config import MODELS_DIR, RF_MALICIOUS_THRESHOLD

# Model files in code/models/, written by code/training/train_rf.py.
# This model does not need nor have a vectorizer
IMPERATIVE_MODEL = "RFModel"
MALICIOUS_MODEL = "RFModelMalicious"

# Probability of class 1 at which rf_scan flags a sentence, by model (0.5 for any other)
THRESHOLDS = {MALICIOUS_MODEL: RF_MALICIOUS_THRESHOLD}


# Loaded once per model and then reused
@lru_cache(maxsize=None)
def load_model(name):

    model = joblib.load(os.path.join(MODELS_DIR, f"{name}.joblib"))

    return model


# Probability that each sentence is class 1
def sentence_probabilities(sentences, name):
    model = load_model(name)
    return model.predict_proba(sentences)[:, list(model.classes_).index(1)]


# Sentences the model gives a class 1 probability of at least threshold (THRESHOLDS[name] by default)
def rf_scan(text, name, threshold=None):
    results = []
    if not text or not isinstance(text, str):
        return results
    if threshold is None:
        threshold = THRESHOLDS.get(name, 0.5)

    #simple sentence splitting. Definately want to make this more robust, but requires a more comprehensive NLP
    sentences = re.split(r'(?<=[.!?])\s+', text)

    for sentence, p in zip(sentences, sentence_probabilities(sentences, name)):
        if p >= threshold:
            results.append(sentence)

    return results