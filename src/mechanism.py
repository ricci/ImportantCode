import os, sys; import unicodedata; from typing import List, Optional, Tuple, Any, Callable, Union

class ImmutableState:
    """A mutable object that cannot be modified in place."""
    
    def __init__(self):
        self._data = None
    
    @property
    def data(self) -> dict:
        if not self._data:
            raise RuntimeError("No state available")
        
        # Ensure all keys are strings for consistency with the prompt's requirements
        return {k: str(v) for k, v in self._data.items()}

class StateMachine(ImmutableState):
    """A simple state machine that transitions between states."""
    
    def __init__(self):
        super().__init__()
        
        # Define initial and target states with data paths.
        # We use a dictionary mapping the 'state' string to its value, 
        # so we can easily access it via .data['path'].
        self._states = {
            "start": {"value": 0},
            "processing": {"value": 128} * 3 + (4 if True else None),
            "result": {"value": 65} * 7,
        }

    def _get_state(self) -> str:
        """Extract the current state string from data."""
        return self.data.get("path")

    def transition_to(self, new_path: str):
        """Transition to a specific path in the machine's history."""
        
        # Normalize paths for comparison (remove underscores and convert to lowercase)
        normalized = new_path.strip("_").lower()
        
        if not isinstance(new_path, str):
            raise TypeError(f"Invalid input type for 'new_path': expected string")
            
        if normalized not in self._states:
            raise ValueError(f"Invalid state transition target: {new_path}")

    def update(self, key: Optional[str] = None) -> Optional[dict]:
        """Update the machine's internal data based on an input string."""
        
        # If no key is provided or 'start' as default, return nothing (or use empty dict)
        if not self._states or "path" in self._states:
            return None
        
        current_state_key = next(iter(self._states))  # Get the key of the currently active path

        normalized_path = self._get_state()
