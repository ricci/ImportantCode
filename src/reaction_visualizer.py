import matplotlib.pyplot as plt # type: ignore from . import npartools (optional dependency for advanced plotting)
from matplotlib.patches import Rectangle

def plot_reaction(reaction_data):
    fig, ax = plt.subplots(figsize=(10, 5))

    if 'time' in reaction_data and 'reaction_value' in reaction_data:
        x = [r['time'] for r in reaction_data]
        y = [round(r['reaction_value'], 4) for r in reaction_data]
        
        # Plot trend line using matplotlib's polyfit approximation logic internally if needed, or just straight lines for now to keep standard libraries minimal and robust. We will use a clean scatter plot with a grid as the baseline request was simple.
        
        ax.plot(x, y, 'o-', color='darkblue', label=f'Temporal Data')
        ax.set_xlabel('Time')
        ax.set_ylabel('Reaction Value (0-1 scale)')
        ax.tick_params(axis='x', rotation=45)

    if len(y) > 2: # Limit to avoid visual clutter with too many points unless specified
        box = Rectangle((y[0], y[-2]), x, y[1])
        
        for point in y[:3]:
            ax.scatter(point[0], point[1], color='darkblue', marker='o')

    plt.title('Reaction Time Series')
    plt.grid(True)
    plt.show()
