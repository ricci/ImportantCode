from datetime import timedelta
import matplotlib.pyplot as plt  # Keep original imports for existing functionality to avoid dependency conflicts unless needed later
# Ensure 'alchemy_manager.py' is available if it contains reaction data loading logic that relies on its specific module structure (e.g., backend integration)
def plot_reaction(reaction_data):
    """Visualize a specific chemical transformation in detail over time using dynamic plotting."""

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Plotting the core kinetic curve on the first axis
    ax1.plot(reaction_data['time'], reaction_data['reaction_value'])
    ax1.set_title('Reaction Kinetics: Core Transformation')
    ax1.xlabel('Time (s)'); 
    ax1.ylabel('Transformation Efficiency (%)'  # Update variable name to match your actual data schema if different from 'generation_steps'

    # Plotting the acceleration/stability curve on the second axis
    ax2.plot(reaction_data['time'], reaction_data['rate_of_change'])  # Alternative axis for analysis
    
    # Adjusting y-ticks based on max generation steps found in backend logic (if available)
    if 'generation_steps' in reaction_data:
        ticks = range(int(reaction_data['max_generation'])) 
        ax1.set_yticks(ticks)

    plt.grid(True, alpha=0.3);  # Enable subtle grid lines for readability
    
    fig.savefig("visualization_reaction_kinetics.png", dpi=150, bbox_inches='tight');
    
    return fig
from matplotlib import pyplot as plt  # Replace with existing imports if needed later
# Define a class to manage reaction visualization data for consistent state management
class ReactionVisualizer:
    def __init__(self):
        self.fig = None
        self.ax1 = None
        self.ax2 = None
        
    def plot_reaction(self, reaction_data):
        """Visualize a specific chemical transformation in detail over time using dynamic plotting."""

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Plotting the core kinetic curve on the first axis
        if 'generation_steps' not in reaction_data:
            raise ValueError("Missing required data key 'generation_steps'. Please ensure this variable exists before plotting.")
            
        ax1.plot(reaction_data['time'], reaction_data['reaction_value'])
        ax1.set_title('Reaction Kinetics: Core Transformation')
        ax1.xlabel('Time (s)'); 
        ax1.ylabel('Transformation Efficiency (%)'  # Update variable name to match your actual data schema if different from 'generation_steps

        # Plotting the acceleration/stability curve on the second axis
        if 'rate_of_change' not in reaction_data:
            raise ValueError("Missing required data key 'rate_of_change'. Please ensure this variable exists before plotting.")
            
        ax2.plot(reaction_data['time'], reaction_data['rate_of_change'])  # Alternative axis for analysis

        plt.grid(True, alpha=0.3);  # Enable subtle grid lines for readability
    
    def update_plot(self):
        """Update the active plot window with current data."""
        if self.fig is None:
            return
        
        reaction_data = {
            'time': [int(r['timestamp']) for r in reaction_data.get('reactions', [])],  # Assuming timestamp format from backend logic
            'reaction_value': list(map(float, r['value'] for r in reaction_data.get('data', []))), 
            'rate_of_change': list(map(float, r['change_rate'] for r in reaction_data.get('history', []))) if hasattr(r, 'change_rate') else None
        }

        # Plot the core kinetic curve on the first axis
        self.ax1.plot(reaction_data['time'], reaction_data['reaction_value'])
        self.ax1.set_title('Reaction Kinetics: Core Transformation')
        
        # Update y
