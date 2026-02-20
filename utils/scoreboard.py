import json
import os
from datetime import datetime
from typing import List, Dict, Optional
from config import SCORE_FILE


class Scoreboard:
    """
    Score manager handling high score persistence.
    
    Attributes:
        file_path: Path to score file
        scores: List of high score entries
    """

    MAX_SCORES = 10

    def __init__(self, file_path: Optional[str] = None):
        """
        Initialize scoreboard.
        
        Args:
            file_path: Score file path, defaults to config value
        """
        self.file_path = file_path or SCORE_FILE
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Ensure score file and directory exist."""
        dir_path = os.path.dirname(self.file_path)
        if dir_path and not os.path.exists(dir_path):
            os.makedirs(dir_path, exist_ok=True)

        if not os.path.exists(self.file_path):
            self._write_scores([])

    def _read_scores(self) -> List[Dict]:
        """Read scores from file."""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('high_scores', [])
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_scores(self, scores: List[Dict]) -> None:
        """Write scores to file."""
        with open(self.file_path, 'w', encoding='utf-8') as f:
            json.dump({'high_scores': scores}, f, indent=2)

    def load_scores(self) -> List[Dict]:
        """
        Load high scores list.
        
        Returns:
            List of score entries sorted by score descending
        """
        scores = self._read_scores()
        return sorted(scores, key=lambda x: x['score'], reverse=True)

    def save_score(self, name: str, score: int) -> int:
        """
        Save a new score.
        
        Args:
            name: Player name
            score: Score value
            
        Returns:
            Rank (1-based), or -1 if not in top scores
        """
        scores = self._read_scores()

        entry = {
            'name': name,
            'score': score,
            'date': datetime.now().strftime('%Y-%m-%d')
        }

        scores.append(entry)
        scores.sort(key=lambda x: x['score'], reverse=True)
        scores = scores[:self.MAX_SCORES]

        self._write_scores(scores)

        for rank, s in enumerate(scores, 1):
            if s['name'] == name and s['score'] == score:
                return rank
        return -1

    def get_high_score(self) -> int:
        """
        Get the highest score.
        
        Returns:
            Highest score or 0 if no scores
        """
        scores = self.load_scores()
        return scores[0]['score'] if scores else 0

    def is_high_score(self, score: int) -> bool:
        """
        Check if score qualifies for high score list.
        
        Args:
            score: Score to check
            
        Returns:
            True if score qualifies
        """
        scores = self.load_scores()
        if len(scores) < self.MAX_SCORES:
            return True
        return score > scores[-1]['score']

    def clear(self) -> None:
        """Clear all scores."""
        self._write_scores([])
