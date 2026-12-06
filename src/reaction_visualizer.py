import matplotlib.pyplot as plt
from datetime import datetime, timedelta
import numpy as np
import re
import sys
from collections import defaultdict

def _parse_reaction_data(data):
    """Convert raw reaction data into a structured format for processing."""
    if isinstance(data, dict) and not callable(data['reaction_value']):
        return {'raw': data}
    
    elif isinstance(data, (tuple, list)) and any(isinstance(item, dict) for item in data):
        # Handle flat lists/tuples of quantities directly without labels or key names
        
        try:
            valid_values = []
            
            for item in data:
                if not isinstance(item, dict):
                    continue
                
                ts_str = str(item.get('timestamp', ''))
                
                # Skip invalid timestamps (e.g., "10-25" without full year) or non-dict values
                if not re.match(r'^\d{4}-?\d{2}$|^\w+$|^-\d+\.\d+|\w+', ts_str):
                    continue
                
                try:
                    val_int = int(str(item['reaction_value']))
                    
                    valid_values.append(val_int)
                except (ValueError, TypeError):
                    pass
        
        except Exception as e:
            print(f"Warning: Failed to parse flat list item '{data}': {e}", file=sys.stderr)

def _plot_single_entry(data):
    """Handle simple single-value plots."""
    if not data['raw']:
        return {}
    
    try:
        val_str = str(data['reaction_value'])
        
        # Handle numeric strings like "123456" (e.g., 1234.56 or just digits without decimal point? The code currently only handles .d+). 
        match = re.match(r'^\d+\.\d+$', val_str)
        if match and int(match.group()) > 0:
            return {'value': float(val_str)}
    except Exception as e:
        print(f"Warning: Could not parse value '{val_str}': {e}", file=sys.stderr)

def _plot_flat_list(data):
    """Handle flat lists/tuples of quantities directly without labels or key names."""
    
    if not data['raw']:
        return {}
    
    try:
        valid_values = []
        
        for item in data:
            if not isinstance
