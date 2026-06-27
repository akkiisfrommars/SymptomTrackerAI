from collections import defaultdict
import re
from typing import List, Dict, Any

class SymptomEntry:
    def __init__(self, date: str, entry: str):
        self.date = date
        self.entry = entry
        self.symptoms = self._extract_symptoms(entry)

    def _extract_symptoms(self, text: str) -> List[str]:
        # Simple keyword-based extraction for demonstration
        # In a real application, this would use NLP models
        potential_symptoms = [
            "headache", "fever", "cough", "fatigue", "nausea", 
            "dizziness", "sore throat", "body aches", "chills",
            "runny nose", "congestion", "shortness of breath", "rash"
        ]
        found_symptoms = []
        text_lower = text.lower()
        for symptom in potential_symptoms:
            if symptom in text_lower:
                found_symptoms.append(symptom)
        return found_symptoms

    def __repr__(self):
        return f"SymptomEntry(date='{self.date}', symptoms={self.symptoms})"

def analyze_entries(entries: List[SymptomEntry]) -> Dict[str, Dict[str, int]]:
    """Analyzes symptom entries to count occurrences over time."""
    symptom_timeline = defaultdict(lambda: defaultdict(int))
    for entry in entries:
        for symptom in entry.symptoms:
            symptom_timeline[entry.date][symptom] += 1
    return dict(symptom_timeline)

def detect_patterns(symptom_timeline: Dict[str, Dict[str, int]]) -> Dict[str, str]:
    """Detects simple patterns in symptom data (e.g., recurring symptoms)."""
    patterns = {}
    symptom_counts = defaultdict(int)
    for date, symptoms_on_date in symptom_timeline.items():
        for symptom, count in symptoms_on_date.items():
            symptom_counts[symptom] += count

    # Example pattern: Identify symptoms that appear frequently
    most_common_threshold = len(symptom_timeline) / 2  # Appears on more than half the days
    for symptom, total_count in symptom_counts.items():
        # This is a very basic check. A real pattern detection would be more sophisticated.
        # For now, let's just report symptoms that appear on a significant number of days.
        days_appeared = sum(1 for date, symptoms_on_date in symptom_timeline.items() if symptom in symptoms_on_date)
        if days_appeared > most_common_threshold:
            patterns[symptom] = f"Appeared on {days_appeared} out of {len(symptom_timeline)} days."

    if not patterns:
        return {"message": "No significant patterns detected with current simple analysis."}
    return patterns
