"""
Project State Management Tool

Provides persistent state operations for long-running projects.
State is stored in .longbuilder/state/ directory.
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Optional


class ProjectStateTool:
    """Project state management operations."""
    
    def __init__(self, state_dir: str = ".longbuilder/state"):
        self.state_dir = Path(state_dir)
        self._ensure_state_dir()
    
    def _ensure_state_dir(self):
        """Create state directory if it doesn't exist."""
        self.state_dir.mkdir(parents=True, exist_ok=True)
        (self.state_dir / "handoffs").mkdir(exist_ok=True)
    
    def _read_json(self, filename: str) -> Dict[str, Any]:
        """Read JSON file from state directory."""
        path = self.state_dir / filename
        if not path.exists():
            return {}
        with open(path, 'r') as f:
            return json.load(f)
    
    def _write_json(self, filename: str, data: Dict[str, Any]):
        """Write JSON file to state directory."""
        path = self.state_dir / filename
        with open(path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def _append_jsonl(self, filename: str, data: Dict[str, Any]):
        """Append JSON line to JSONL file."""
        path = self.state_dir / filename
        with open(path, 'a') as f:
            json.dump(data, f)
            f.write('\n')
    
    def _read_text(self, filename: str) -> str:
        """Read text file from state directory."""
        path = self.state_dir / filename
        if not path.exists():
            return ""
        with open(path, 'r') as f:
            return f.read()
    
    def _write_text(self, filename: str, content: str):
        """Write text file to state directory."""
        path = self.state_dir / filename
        with open(path, 'w') as f:
            f.write(content)
    
    # Public API
    
    def get_phase(self) -> Dict[str, Any]:
        """Get current phase information."""
        return self._read_json("current-phase.json")
    
    def set_phase(self, phase_data: Dict[str, Any]) -> Dict[str, Any]:
        """Set current phase information."""
        phase_data["updated_at"] = datetime.utcnow().isoformat()
        self._write_json("current-phase.json", phase_data)
        return {"status": "ok", "phase": phase_data.get("phase")}
    
    def get_feature(self, feature_id: str) -> Optional[Dict[str, Any]]:
        """Get status of a specific feature."""
        features = self._read_json("feature-status.json")
        return features.get(feature_id)
    
    def update_feature(self, feature_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Update feature status."""
        features = self._read_json("feature-status.json")
        
        if feature_id not in features:
            features[feature_id] = {"id": feature_id}
        
        features[feature_id].update(data)
        features[feature_id]["updated_at"] = datetime.utcnow().isoformat()
        
        self._write_json("feature-status.json", features)
        return {"status": "ok", "feature_id": feature_id}
    
    def get_all_features(self) -> Dict[str, Dict[str, Any]]:
        """Get status of all features."""
        return self._read_json("feature-status.json")
    
    def log_action(self, action_data: Dict[str, Any]) -> Dict[str, Any]:
        """Log an action to the session log."""
        action_data["timestamp"] = datetime.utcnow().isoformat()
        self._append_jsonl("session-log.jsonl", action_data)
        return {"status": "ok", "logged": True}
    
    def get_next_action(self) -> str:
        """Get next action description."""
        return self._read_text("next-action.txt")
    
    def set_next_action(self, action: str) -> Dict[str, Any]:
        """Set next action description."""
        self._write_text("next-action.txt", action)
        return {"status": "ok", "next_action": action}
    
    def create_handoff(self, content: str) -> Dict[str, Any]:
        """Create a handoff document for the next session."""
        timestamp = datetime.utcnow().strftime("%Y%m%d-%H%M%S")
        filename = f"handoff-{timestamp}.md"
        path = self.state_dir / "handoffs" / filename
        
        with open(path, 'w') as f:
            f.write(content)
        
        return {
            "status": "ok",
            "handoff_path": str(path),
            "filename": filename
        }
    
    def get_latest_handoff(self) -> Optional[str]:
        """Get the most recent handoff document."""
        handoffs_dir = self.state_dir / "handoffs"
        if not handoffs_dir.exists():
            return None
        
        handoff_files = sorted(handoffs_dir.glob("handoff-*.md"), reverse=True)
        if not handoff_files:
            return None
        
        with open(handoff_files[0], 'r') as f:
            return f.read()
    
    def get_session_log(self, limit: Optional[int] = None) -> list:
        """Get session log entries."""
        log_file = self.state_dir / "session-log.jsonl"
        if not log_file.exists():
            return []
        
        entries = []
        with open(log_file, 'r') as f:
            for line in f:
                entries.append(json.loads(line))
        
        if limit:
            return entries[-limit:]
        return entries


async def mount(coordinator, config: Dict[str, Any]) -> Dict[str, Any]:
    """
    Mount the project state tool.
    
    Args:
        coordinator: Amplifier coordinator
        config: Tool configuration
            - state_dir: Directory for state files (default: .longbuilder/state)
    
    Returns:
        Tool functions dictionary
    """
    state_dir = config.get("state_dir", ".longbuilder/state")
    tool = ProjectStateTool(state_dir)
    
    return {
        "get_phase": tool.get_phase,
        "set_phase": tool.set_phase,
        "get_feature": tool.get_feature,
        "update_feature": tool.update_feature,
        "get_all_features": tool.get_all_features,
        "log_action": tool.log_action,
        "get_next_action": tool.get_next_action,
        "set_next_action": tool.set_next_action,
        "create_handoff": tool.create_handoff,
        "get_latest_handoff": tool.get_latest_handoff,
        "get_session_log": tool.get_session_log,
    }
