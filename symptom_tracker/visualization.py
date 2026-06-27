import matplotlib.pyplot as plt
import pandas as pd
from typing import Dict, List, Any

def plot_symptom_timeline(symptom_timeline: Dict[str, Dict[str, int]], output_path: str = "symptom_timeline.png"):
    """Generates and saves an interactive timeline visualization of symptoms."""
    if not symptom_timeline:
        print("No data to plot.")
        return

    # Convert to DataFrame for easier plotting
    df = pd.DataFrame.from_dict(symptom_timeline, orient='index').fillna(0)
    df.index = pd.to_datetime(df.index)
    df = df.sort_index()

    # Melt DataFrame for plotting
    df_melted = df.reset_index().melt(id_vars='index', var_name='Symptom', value_name='Count')
    df_melted = df_melted[df_melted['Count'] > 0] # Only plot symptoms that actually occurred

    if df_melted.empty:
        print("No symptoms found in the timeline to plot.")
        return

    # Create the plot
    plt.figure(figsize=(12, 8))
    # Using scatter plot for individual occurrences, color-coded by symptom
    for symptom in df_melted['Symptom'].unique():
        symptom_data = df_melted[df_melted['Symptom'] == symptom]
        plt.scatter(symptom_data['index'], [symptom] * len(symptom_data), label=symptom, s=100, alpha=0.7)

    plt.title('Symptom Progression Over Time')
    plt.xlabel('Date')
    plt.ylabel('Symptom')
    plt.yticks(rotation=45, ha='right')
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    plt.tight_layout()

    try:
        plt.savefig(output_path)
        print(f"Timeline visualization saved to {output_path}")
    except Exception as e:
        print(f"Error saving plot: {e}")

    # plt.show() # Uncomment to display plot interactively
