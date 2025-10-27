import spacy

class AnalyzerAgent:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_lg")

    def extract_key_terms(self, text: str) -> list:
        doc = self.nlp(text)
        key_terms = []
        for ent in doc.ents:
            key_terms.append({
                "term_type": ent.label_,
                "value": ent.text,
                "location_start": ent.start_char,
                "location_end": ent.end_char,
            })
        return key_terms
