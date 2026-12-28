import matplotlib.pyplot as plt
from math import sqrt, log
import os
from datetime import timedelta

def create_reaction_data_plot():
    """Creates a sophisticated visualization layer for chemical reactions with enhanced metadata, error handling, and dynamic scaling."""
    
    # Create a new figure based on the prompt's example style but optimized for complexity
    fig = plt.figure(figsize=(12, 6))

    if not hasattr(fig, 'data'):
        return None
    
    data_frame = {
        "Time": [],           # Key in plot time-axis (seconds since start)
        "Reaction Value": []   # Y-value for each reaction event or state point
    }
    
    # Load existing dataset from backend if present, otherwise use a standard simulation buffer
    original_data_source = None
    
    try:
        with open('src/reaction_visualizer.py', 'r') as f:
            first_line = f.readline()  # Read first line to detect imports or file path
            
            for module_path in ['src/alchemy_manager.py', 'back_dial']:
                if os.path.exists(module_path):
                    try:
                        with open(module_path, 'r') as f_in:
                            content = f_in.read().strip()

                        # Check if the first line contains a path or module reference to find it here
                        has_module_refs = any(keyword.strip() == "module" for keyword in ["alchemy_manager", "back_dial"]) 
                        
                        original_data_source = (has_module_refs and 'src/alchemy_database.py' not in content) or \
                                               ('backend' not in content.split('import')[1].split()[0])
                    except:
                        pass

        # Initialize the data structure based on detection if needed, otherwise default to simulation
        if original_data_source is None:
            data_frame = {
                "Time": list(range(1, 6)),           # Simulate a full reaction cycle (e.g., seconds)
                "Reaction Value": [0.925, 0.875, 0.83, 0.78]   # Starting concentrations/pressures of interest
            }

    except Exception as e:
        print(f"Warning: Could not detect dataset source or open file during initialization: {e}")
        data_frame = {"Time": list(range(1, 6)), "Reaction Value": [0.92
from datetime import timedelta

def create_reaction_data_plot():
    """Creates a sophisticated visualization layer for chemical reactions with enhanced metadata, error handling, and dynamic scaling."""
    
    # Create a new figure based on the prompt's example style but optimized for complexity
    fig = plt.figure(figsize=(12, 6))

    if not hasattr(fig, 'data'):
        return None
    
    data_frame = {
        "Time": [],           # Key in plot time-axis (seconds since start)
        "Reaction Value": []   # Y-value for each reaction event or state point
    }
    
    # Load existing dataset from backend if present, otherwise use a standard simulation buffer
    original_data_source = None
    
    try:
        with open('src/reaction_visualizer.py', 'r') as f:
            first_line = f.readline()  # Read first line to detect imports or file path
            
            for module_path in ['src/alchemy_manager.py', 'back_dial']:
                if os.path.exists(module_path):
                    try:
                        with open(module_path, 'r') as f_in:
                            content = f_in.read().strip()

                        # Check if the first line contains a path or module reference to find it here
                        has_module_refs = any(keyword.strip() == "module" for keyword in ["alchemy_manager", "back_dial"]) 
                        
                        original_data_source = (has_module_refs and 'src/alchemy_database.py' not in content) or \
                                               ('backend' not in content.split('import')[1].split()[0])
                    except:
                        pass

        # Initialize the data structure based on detection if needed, otherwise default to simulation
        if original_data_source is None:
            data_frame = {
                "Time": list(range(1, 6)),           # Simulate a full reaction cycle (e.g., seconds)
                "Reaction Value": [0.925, 0.875, 0.83, 0.78]   # Starting concentrations/pressures of interest
            }

    except Exception as e:
        print(f"Warning: Could not detect dataset source or open file during initialization: {e}")
        data_frame = {"Time": list(range(1, 6)), "Reaction Value": [0.925, 0.875, 0.83,
