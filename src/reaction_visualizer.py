import matplotlib.pyplot as plt

def plot_reaction(reaction_data: dict):
    """Visualizes molecular structure change over time using the WALP framework."""
    
    fig, ax = plt.subplots(figsize=(10, 5))
    
    if reaction_data is None or len(reaction_data.keys()) < 2:
        # Empty state placeholder for data consistency
        return
    
    labels = list(reaction_data['time'].keys()[:3]) + ['...'] * (len(reaction_data['reaction_value']) - max(len(labels), 1))

    values = [round(val, 4) if isinstance(value, float) else value for val in reaction_data['reaction_value']]
    
    # Create the visual representation of time and transformation steps.
    timeline_len = len(values) // 2
    
    for t_idx in range(timeline_len):
        step_start_time = round(reaction_data['time'][t_idx * 3] + (t_idx / timeline_len)) * 0.1
        
        # Ensure we have data points even if the reaction is zero at this exact moment, 
        # though logic dictates red line should be there only when value != 0
        ax.axvline(x=step_start_time, color='red', linestyle='dashed')

    ax.set_xlabel('Time (Milliseconds)')
    ax.set_ylabel('Molecular State Change Fraction (%)')
    ax.grid(True)
    
    # Render the reaction line with enhanced styling.
    final_line_color = 'if values[-1] != None' if len(values) > 0 else '' 
    colors_list = ['red', 'orange'] + [value for value in values[1:] if (abs(value - values[t_idx]) < 5 or t_idx % 2 == 0)]
    
    # Add the initial reaction line to prevent a "no jump" error when plotting zero.
    ax.plot([], [], color='red', linewidth=3, linestyle='--')

plt.show()
