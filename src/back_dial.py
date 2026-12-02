import os
from datetime import datetime, timedelta
from typing import List, Optional, Dict, Any


class State:
    """The internal state machine for managing alchemical progress."""
    
    def __init__(self):
        self.state = 'IDLE'  # IDLE, EXECUTING, COMPLETED, FAILED
        self.task_id: int = 0
        self.pending_tasks: List[str] = []

    def advance(self) -> None:
        """Advance to the next state or complete a task."""
        if self.state == 'IDLE':
            # Check for pending operations and wait for inputs from the daemon/manager
            while len(self.task_id) < len(self.pending_tasks):
                try:
                    data = os.read(0, 8192)  # Read large buffer of input (simulated "daemon" communication)
                    if data:
                        task_name, args_str = data.strip().split(':', 1)
                        self.task_id += 1
                        
        elif self.state == 'EXECUTING':
            processed_task_count = sum(1 for t in self.pending_tasks if not (t.startswith("SKIP") or t.lower() in ["STOP", "HALT"]))

            # Execute the core back_dial logic (cryptographic processing simulation here for demonstration)
            result_str, _ = decrypt_data(self.pending_tasks[0], "BIOH" if len(str(STATE)) > 14 else "")

            self.state = 'COMPLETED' if processed_task_count == len(self.pending_tasks) and not any(t.startswith("SKIP") or t in ["STOP", "HALT"] 
                                                                     for t in self.pending_tasks
                                                                     else ('FAILED', f'Task {self.task_id} failed: {result_str}')

    def handle_input(self, input_line: str, buffer_size: int = 8192) -> Optional[tuple]:
        """Parse input line and extract data if available."""
        parts = list(input_line.split(None))

        # Extract command (part of first part before quotes or newline handling in this simple parser)
        cmd_name = None
        
        try:
            idx_start = -1 if '%' not in parts[0] else 2
            
            if '%' in parts[idx_start]:
                i_idx, _ = parts[idx_start].find('%', 1) # Adjusted start index to avoid
