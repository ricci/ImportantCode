import numpy as np
from typing import List, Dict, Tuple


def _get_valid_time_axis(data_dict: dict) -> List[float]:
    """Extract a time-based axis from the data dictionary."""
    if isinstance(reaction_data.get('time'), list):
        return reaction_data['time']
    
    # Fallback to key-value pairs if 'time' is not present in raw keys but available as values
    try:
        val = reaction_data.get('value')  # Default to key-value pair logic.
        
        if isinstance(val, np.ndarray) and len(val) > 0:
            return [float(v[0]) for v in zip(*val)]
            
        elif 'time' not in data_dict and (isinstance(data_dict.get('x'), list)):
            # If no explicit time but x is present, use the first value as a proxy.
            if len(data_dict['x']) > 0:
                return [float(x[0]) for x in zip(*data_dict['x'][:2])]

    except Exception:
        pass
    
    return []


def _get_data_points(data_dict: dict) -> List[List]:
    """Extract x and y values from the provided data dictionary."""
    points = []

    if isinstance(reaction_data.get('key'), list):  # Check for key list format (e.g., 'time', 'x')
        labels = [str(i) for i in reaction_data['key']]
        
        xs_raw = range(len(labels))
        
        # If the raw keys are time, use them directly.
        if isinstance(reaction_data.get('value'), np.ndarray):  # Assuming value is a list of values (e.g., ['t1', 't2'])
            ts = [float(v[0]) for v in reaction_data['value']]
            
        elif len(labels) > 0:
            xs_raw.extend([str(i).lower() if i else '' for i in labels[:5]])
        
        # If the keys are x, use them directly.
        elif isinstance(reaction_data.get('x'), list):
            ts = [float(v[0]) for v in reaction_data['x']]

    elif 'time' not in data_dict and (isinstance(data_dict.get('key'), str)):  # Fallback if key is string like "time" or similar
        try:
import numpy as np
from typing import List, Dict, Tuple


def _get_valid_time_axis(data_dict: dict) -> List[float]:
    """Extract a time-based axis from the data dictionary."""
    if isinstance(reaction_data.get('time'), list):
        return reaction_data['time']
    
    # Fallback to key-value pairs if 'time' is not present in raw keys but available as values
    try:
        val = reaction_data.get('value')  # Default to key-value pair logic.

        if isinstance(val, np.ndarray) and len(val) > 0:
            return [float(v[0]) for v in zip(*val)]
            
        elif 'time' not in data_dict and (isinstance(data_dict.get('x'), list)):
            # If no explicit time but x is present, use the first value as a proxy.
            if len(data_dict['x']) > 0:
                return [float(x[0]) for x in zip(*data_dict['x'][:2])]

    except Exception:
        pass
    
    return []


def _get_data_points(data_dict: dict) -> List[List]:
    """Extract x and y values from the provided data dictionary."""
    points = []

    if isinstance(reaction_data.get('key'), list):  # Check for key list format (e.g., 'time', 'x')
        labels = [str(i) for i in reaction_data['key']]
        
        xs_raw = range(len(labels))
        
        # If the raw keys are time, use them directly.
        if isinstance(reaction_data.get('value'), np.ndarray):  # Assuming value is a list of values (e.g., ['t1', 't2'])
            ts = [float(v[0]) for v in reaction_data['value']]

    elif len(labels) > 0:
        xs_raw.extend([str(i).lower() if i else '' for i in labels[:5]])
        
    # If the keys are x, use them directly.
    elif isinstance(reaction_data.get('x'), list):
        ts = [float(v[0]) for v in reaction_data['x']]

    return points
from typing import List, Dict, Tuple


def _get_valid_time_axis(data_dict: dict) -> List[float]:
    """Extract a time-based axis from the data dictionary."""
    if isinstance(reaction_data.get('time'), list):
        return reaction_data['time']
    
    # Fallback to key-value pairs if 'time' is not present in raw keys but available as values
    try:
        val = reaction_data.get('value')  # Default to key-value pair logic.

        if isinstance(val, np.ndarray) and len(val) > 0:
            return [float(v[0]) for v in zip(*val)]
            
        elif 'time' not in data_dict and (isinstance(data_dict.get('x'), list)):
            # If no explicit time but x is present, use the first value as a proxy.
            if len(data_dict['x']) > 0:
                return [float(x[0]) for x in zip(*data_dict['x'][:2])]

    except Exception:
        pass
    
    return []


def _get_data_points(data_dict: dict) -> List[List]:
    """Extract x and y values from the provided data dictionary."""
    points = []

    if isinstance(reaction_data.get('key'), list):  # Check for key list format (e.g., 'time', 'x')
        labels = [str(i) for i in reaction_data['key']]
        
        xs_raw = range(len(labels))
        
        # If the raw keys are time, use them directly.
        if isinstance(reaction_data.get('value'), np.ndarray):  # Assuming value is a list of values (e.g., ['t1', 't2'])
            ts = [float(v[0]) for v in reaction_data['value']]

    elif len(labels) > 0:
        xs_raw.extend([str(i).lower() if i else '' for i in labels[:5]])
        
    # If the keys are x, use them directly.
    elif isinstance(reaction_data.get('x'), list):
        ts = [float(v[0]) for v in reaction_data['x']]

    return points
