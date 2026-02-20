import pytest
import tempfile
import os
from utils.scoreboard import Scoreboard


class TestScoreboard:
    """Scoreboard class tests."""

    @pytest.fixture
    def temp_score_file(self):
        """Create a temporary score file."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            f.write('{"high_scores": []}')
            yield f.name
        os.unlink(f.name)

    def test_initialization(self, temp_score_file):
        """Test scoreboard initialization."""
        sb = Scoreboard(temp_score_file)
        assert sb.file_path == temp_score_file

    def test_load_empty_scores(self, temp_score_file):
        """Test loading empty scores."""
        sb = Scoreboard(temp_score_file)
        scores = sb.load_scores()
        assert scores == []

    def test_save_score(self, temp_score_file):
        """Test saving a score."""
        sb = Scoreboard(temp_score_file)
        rank = sb.save_score('TEST', 100)
        scores = sb.load_scores()
        assert len(scores) == 1
        assert scores[0]['name'] == 'TEST'
        assert scores[0]['score'] == 100
        assert rank == 1

    def test_multiple_scores_sorted(self, temp_score_file):
        """Test scores are sorted by score descending."""
        sb = Scoreboard(temp_score_file)
        sb.save_score('AAA', 50)
        sb.save_score('BBB', 100)
        sb.save_score('CCC', 75)
        scores = sb.load_scores()
        assert scores[0]['score'] == 100
        assert scores[1]['score'] == 75
        assert scores[2]['score'] == 50

    def test_high_score(self, temp_score_file):
        """Test get_high_score."""
        sb = Scoreboard(temp_score_file)
        sb.save_score('AAA', 50)
        sb.save_score('BBB', 100)
        assert sb.get_high_score() == 100

    def test_high_score_empty(self, temp_score_file):
        """Test get_high_score with no scores."""
        sb = Scoreboard(temp_score_file)
        assert sb.get_high_score() == 0

    def test_is_high_score_true(self, temp_score_file):
        """Test is_high_score returns True for high score."""
        sb = Scoreboard(temp_score_file)
        for i in range(10):
            sb.save_score(f'P{i}', (i + 1) * 10)
        assert sb.is_high_score(200) is True

    def test_is_high_score_false(self, temp_score_file):
        """Test is_high_score returns False for low score."""
        sb = Scoreboard(temp_score_file)
        for i in range(10):
            sb.save_score(f'P{i}', (i + 1) * 10)
        assert sb.is_high_score(5) is False

    def test_is_high_score_when_not_full(self, temp_score_file):
        """Test is_high_score returns True when list not full."""
        sb = Scoreboard(temp_score_file)
        sb.save_score('A', 100)
        assert sb.is_high_score(50) is True

    def test_max_scores_limit(self, temp_score_file):
        """Test scores are limited to MAX_SCORES."""
        sb = Scoreboard(temp_score_file)
        for i in range(15):
            sb.save_score(f'P{i}', i * 10)
        scores = sb.load_scores()
        assert len(scores) == sb.MAX_SCORES

    def test_ranking(self, temp_score_file):
        """Test score ranking."""
        sb = Scoreboard(temp_score_file)
        rank1 = sb.save_score('AAA', 100)
        rank2 = sb.save_score('BBB', 200)
        rank3 = sb.save_score('CCC', 50)
        assert rank1 == 1
        assert rank2 == 1
        assert rank3 == 3

    def test_rank_not_in_top(self, temp_score_file):
        """Test rank returns -1 for score not in top."""
        sb = Scoreboard(temp_score_file)
        for i in range(10):
            sb.save_score(f'P{i}', (i + 1) * 100)
        rank = sb.save_score('LOW', 1)
        assert rank == -1

    def test_clear(self, temp_score_file):
        """Test clear removes all scores."""
        sb = Scoreboard(temp_score_file)
        sb.save_score('A', 100)
        sb.save_score('B', 200)
        sb.clear()
        scores = sb.load_scores()
        assert scores == []

    def test_creates_directory(self):
        """Test scoreboard creates directory if not exists."""
        with tempfile.TemporaryDirectory() as tmpdir:
            score_path = os.path.join(tmpdir, 'subdir', 'scores.json')
            sb = Scoreboard(score_path)
            assert os.path.exists(score_path)

    def test_score_has_date(self, temp_score_file):
        """Test saved score has date field."""
        sb = Scoreboard(temp_score_file)
        sb.save_score('TEST', 100)
        scores = sb.load_scores()
        assert 'date' in scores[0]
