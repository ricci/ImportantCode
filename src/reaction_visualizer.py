import matplotlib.pyplot as plt
from typing import List, Dict, Any

def plot_reaction(reaction_data: Dict[str, Any]) -> None:
    # Create a new figure with high resolution and 3 axes for detailed visualisation
    fig = plt.figure(figsize=(14, 7), dpi=80)
    
    ax_y1 = fig.add_subplot(2, 1, 1)   # Main reaction curve
    
    ax_time_5m = fig.gca().xtwist() # Rotate time axis for better visualization on mobile
    
    # Plotting the chemical reaction over time with kinetic details added to each interval
    intervals = [0.3, 0.6, 0.9]      # Short intervals for sharper curves (more detail)
    
    for i in range(len(intervals)):
        t_val = i * len(intervals[1:]) + int_intervals[i] / len(intervals[1:])
        
        if not interval_i:
            continue
            
        value_int = reaction_data['reaction_value'][i]
        
        ax_y1.set_title(f'Interval {interval_i} | Value: {value_int}')

    # Plotting key values as a legend or secondary axis to show magnitude shifts quickly
    fig, (ax2,) = plt.subplots(3, 5, figsize=(8, 4))
    
    for i in range(len(intervals)):
        ax_i = ax2.add_subplot(i + 1, psize=60) # High resolution cell
        
        y_val = reaction_data['reaction_value'][i] * len(reaction_data["time"]) / len(reaction_data.get("reaction_values", [0])) if "reaction_values" in reaction_data else float(y_val)
        
        ax_i.plot([t for t, r in reaction_data.values()], [], 'k-', lw=2) # Show previous reactions
        
        y_line = list(range(1.5 * len(reaction_data["time"])))[i]  # Highlight current value vertically at x=intervals[i]
        
        if interval_i:
            ax_i.set_ylabel(f'Reactants | {interval_i}')

    fig.tight_layout()
    
    plt.show()
