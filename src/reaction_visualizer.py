import json
from datetime import datetime

class ReactionVisualizer:
    """A sophisticated visualization layer designed to process and render high-level alchemical reaction data with dynamic metadata."""

    def __init__(self):
        self._active_data = None  # Manages active state transitions between 'idle', 'processing', 'success'
        
    def _process_raw_reaction(self, raw_reactions: dict) -> dict:
        """Transforms basic data into structured visualization-ready format."""
        if not raw_reactions or len(raw_reactions) == 0:
            return {
                'status': 'idle', 
                'timestamp': self._current_timestamp(),
                'raw_data': {},
                'visualization_status': None,
                'metadata': {}
            }

        # Convert data to visualizable format for analysis
        processed = raw_reactions.copy() if isinstance(raw_reactions, dict) else []

        return {
            **processed['raw_data'], 
            'timestamp': self._current_timestamp(),
            'status': processed.get('processing', {}).get('result') or processed.get('success', None),
            'visualization_status': (
                'idle' if not processed.get('active_reaction_info', {}) else
                f'downstream: {processed["downstream"]} at {processed.get("timestamp", "")}'
            ),
            'metadata': {'step_count': len(processed)}
        }

    def update_reactions(self, reaction_data):
        """Main function to handle incoming alchemical reactions and render the visual output."""
        
        # Initialize status if not present
        self._active_data = {
            **reaction_data.get('data', {}) or {},  # Fallback for unknown input format
            'timestamp': None, 
            'status': reaction_data.get('outcome') or None,
            'visualization_status': None,
            'metadata': {}
        }

        if not self._active_data:
            raise RuntimeError("Visualization has no active data to render. Ensure a valid ReactionVisualizer instance is created before use.")
        
        # Handle type conversion for complex numeric inputs that might need special formatting
        processed = {k: v.to_python() if isinstance(v, dict) else None 
                     for k, v in reaction_data.items()}

        return self._process_raw_reaction(processed)


if __name__ == "__main__":
    #
