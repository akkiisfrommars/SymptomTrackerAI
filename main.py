import argparse
from symptom_tracker.core import SymptomEntry, analyze_entries, detect_patterns
from symptom_tracker.utils import load_entries_from_json, save_analysis_to_json
from symptom_tracker.visualization import plot_symptom_timeline

def main():
    parser = argparse.ArgumentParser(description="AI-Powered Symptom Timeline Visualizer")
    parser.add_argument("--input", type=str, default="health_diary.json", help="Path to the input JSON file containing health diary entries.")
    parser.add_argument("--output_plot", type=str, default="symptom_timeline.png", help="Path to save the timeline visualization image.")
    parser.add_argument("--output_analysis", type=str, default="analysis_results.json", help="Path to save the analysis results.")

    args = parser.parse_args()

    # 1. Load data
    raw_entries_data = load_entries_from_json(args.input)
    if not raw_entries_data:
        print("No entries loaded. Exiting.")
        return

    # 2. Process entries into SymptomEntry objects
    entries = []
    for item in raw_entries_data:
        if 'date' in item and 'entry' in item:
            entries.append(SymptomEntry(date=item['date'], entry=item['entry']))
        else:
            print(f"Skipping invalid entry: {item}. Missing 'date' or 'entry'.")

    if not entries:
        print("No valid entries processed. Exiting.")
        return

    # 3. Analyze symptom timeline
    symptom_timeline = analyze_entries(entries)
    print("\n--- Symptom Timeline Analysis ---")
    for date, symptoms in symptom_timeline.items():
        print(f"{date}: {symptoms}")

    # 4. Detect patterns
    patterns = detect_patterns(symptom_timeline)
    print("\n--- AI-Driven Pattern Detection ---")
    if patterns:
        for symptom, pattern_desc in patterns.items():
            print(f"- {symptom}: {pattern_desc}")
    else:
        print("No significant patterns detected.")

    # 5. Save analysis results
    analysis_results = {
        "symptom_timeline": symptom_timeline,
        "detected_patterns": patterns
    }
    save_analysis_to_json(analysis_results, args.output_analysis)

    # 6. Visualize timeline
    plot_symptom_timeline(symptom_timeline, args.output_plot)

if __name__ == "__main__":
    # Create a dummy health_diary.json if it doesn't exist for initial run
    import os
    if not os.path.exists("health_diary.json"):
        dummy_data = [
            {"date": "2023-10-26", "entry": "Woke up with a terrible headache and slight fever. Felt very fatigued."},
            {"date": "2023-10-27", "entry": "Headache is still present, fever is gone. Developed a dry cough."},
            {"date": "2023-10-28", "entry": "Cough is worse, feeling very tired. Slight nausea."},
            {"date": "2023-10-29", "entry": "Feeling a bit better. Headache is mild. Cough is less frequent."},
            {"date": "2023-10-30", "entry": "No headache today. Cough is almost gone. Feeling more energetic."},
            {"date": "2023-11-01", "entry": "Sudden onset of fever and body aches. Feeling chills."},
            {"date": "2023-11-02", "entry": "Fever persists, body aches are intense. Also have a sore throat."},
            {"date": "2023-11-03", "entry": "Fever is down, but still have body aches and a sore throat. Some congestion."},
            {"date": "2023-11-04", "entry": "Feeling much better. Sore throat is gone. Mild congestion remains."}
        ]
        try:
            with open("health_diary.json", "w") as f:
                json.dump(dummy_data, f, indent=4)
            print("Created dummy 'health_diary.json' for demonstration.")
        except IOError:
            print("Warning: Could not create dummy 'health_diary.json'. Please create it manually.")

    main()
