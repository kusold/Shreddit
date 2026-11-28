"""Tests for the Shredder class."""
from unittest.mock import Mock, patch

from shreddit.shredder import Shredder


class TestShredderWhitelist:
    """Tests for whitelist checking functionality."""

    @patch('shreddit.shredder.praw.Reddit')
    def test_check_whitelist_by_subreddit(self, mock_reddit):
        """Test that items from whitelisted subreddits are identified correctly."""
        mock_reddit.return_value.user.me.return_value = Mock(name="testuser")

        config = {
            "hours": 24,
            "nuke_hours": 720,
            "item": "comments",
            "sort": "new",
            "verbose": False,
            "whitelist": ["test_subreddit"],
            "whitelist_ids": [],
            "whitelist_distinguished": False,
            "whitelist_gilded": False,
            "multi_whitelist": [],
            "blacklist": [],
            "multi_blacklist": [],
            "save_directory": None,
            "trial_run": True,
            "clear_vote": False,
            "replacement_format": "dot",
            "max_score": None,
            "keep_a_copy": False,
            "batch_cooldown": 10
        }

        shredder = Shredder(config, "default")

        # Create a mock item from the whitelisted subreddit
        item = Mock()
        item.subreddit = "test_subreddit"
        item.id = "abc123"
        item.distinguished = False
        item.gilded = False
        item.score = 1

        assert shredder._check_whitelist(item) is True

    @patch('shreddit.shredder.praw.Reddit')
    def test_check_whitelist_by_id(self, mock_reddit):
        """Test that items with whitelisted IDs are identified correctly."""
        mock_reddit.return_value.user.me.return_value = Mock(name="testuser")

        config = {
            "hours": 24,
            "nuke_hours": 720,
            "item": "comments",
            "sort": "new",
            "verbose": False,
            "whitelist": [],
            "whitelist_ids": ["abc123"],
            "whitelist_distinguished": False,
            "whitelist_gilded": False,
            "multi_whitelist": [],
            "blacklist": [],
            "multi_blacklist": [],
            "save_directory": None,
            "trial_run": True,
            "clear_vote": False,
            "replacement_format": "dot",
            "max_score": None,
            "keep_a_copy": False,
            "batch_cooldown": 10
        }

        shredder = Shredder(config, "default")

        # Create a mock item with the whitelisted ID
        item = Mock()
        item.subreddit = "random_subreddit"
        item.id = "abc123"
        item.distinguished = False
        item.gilded = False
        item.score = 1

        assert shredder._check_whitelist(item) is True

    @patch('shreddit.shredder.praw.Reddit')
    def test_check_whitelist_distinguished(self, mock_reddit):
        """Test that distinguished posts are whitelisted when enabled."""
        mock_reddit.return_value.user.me.return_value = Mock(name="testuser")

        config = {
            "hours": 24,
            "nuke_hours": 720,
            "item": "comments",
            "sort": "new",
            "verbose": False,
            "whitelist": [],
            "whitelist_ids": [],
            "whitelist_distinguished": True,
            "whitelist_gilded": False,
            "multi_whitelist": [],
            "blacklist": [],
            "multi_blacklist": [],
            "save_directory": None,
            "trial_run": True,
            "clear_vote": False,
            "replacement_format": "dot",
            "max_score": None,
            "keep_a_copy": False,
            "batch_cooldown": 10
        }

        shredder = Shredder(config, "default")

        # Create a mock distinguished item
        item = Mock()
        item.subreddit = "random_subreddit"
        item.id = "xyz789"
        item.distinguished = True
        item.gilded = False
        item.score = 1

        assert shredder._check_whitelist(item) is True

    @patch('shreddit.shredder.praw.Reddit')
    def test_check_whitelist_not_whitelisted(self, mock_reddit):
        """Test that non-whitelisted items return False."""
        mock_reddit.return_value.user.me.return_value = Mock(name="testuser")

        config = {
            "hours": 24,
            "nuke_hours": 720,
            "item": "comments",
            "sort": "new",
            "verbose": False,
            "whitelist": ["different_subreddit"],
            "whitelist_ids": ["different_id"],
            "whitelist_distinguished": False,
            "whitelist_gilded": False,
            "multi_whitelist": [],
            "blacklist": [],
            "multi_blacklist": [],
            "save_directory": None,
            "trial_run": True,
            "clear_vote": False,
            "replacement_format": "dot",
            "max_score": None,
            "keep_a_copy": False,
            "batch_cooldown": 10
        }

        shredder = Shredder(config, "default")

        # Create a mock item that doesn't match any whitelist criteria
        item = Mock()
        item.subreddit = "random_subreddit"
        item.id = "xyz789"
        item.distinguished = False
        item.gilded = False
        item.score = 1

        assert shredder._check_whitelist(item) is False


class TestShredderConnection:
    """Tests for connection and authentication."""

    @patch('shreddit.shredder.praw.Reddit')
    def test_connect_success(self, mock_reddit):
        """Test successful connection to Reddit."""
        mock_reddit.return_value.user.me.return_value = Mock(name="testuser")

        config = {
            "hours": 24,
            "nuke_hours": 720,
            "item": "comments",
            "sort": "new",
            "verbose": False,
            "whitelist": [],
            "whitelist_ids": [],
            "whitelist_distinguished": False,
            "whitelist_gilded": False,
            "multi_whitelist": [],
            "blacklist": [],
            "multi_blacklist": [],
            "save_directory": None,
            "trial_run": True,
            "clear_vote": False,
            "replacement_format": "dot",
            "max_score": None,
            "keep_a_copy": False,
            "batch_cooldown": 10
        }

        # Should not raise an exception
        shredder = Shredder(config, "default")
        assert shredder._username is not None


def _make_config(**overrides):
    """Build a full Shredder config, with overrides for the option under test."""
    config = {
        "hours": 24,
        "nuke_hours": 720,
        "item": "comments",
        "sort": "new",
        "verbose": False,
        "whitelist": [],
        "whitelist_ids": [],
        "whitelist_distinguished": False,
        "whitelist_gilded": False,
        "multi_whitelist": [],
        "blacklist": [],
        "multi_blacklist": [],
        "save_directory": None,
        "trial_run": False,
        "clear_vote": False,
        "replacement_format": "none",
        "max_score": None,
        "keep_a_copy": False,
        "batch_cooldown": 60,
        "remove_delay_range": [0, 0],
    }
    config.update(overrides)
    return config


class TestShredderRemove:
    """Tests for item removal, replacement text, and pacing."""

    @patch('shreddit.shredder.praw.Reddit')
    def test_remove_comment_skips_edit_when_replacement_none(self, mock_reddit):
        """With replacement_format "none" the comment must be deleted without being edited."""
        mock_reddit.return_value.user.me.return_value = Mock(name="testuser")
        shredder = Shredder(_make_config(replacement_format="none"), "default")

        comment = Mock()
        comment.subreddit = "test_subreddit"
        comment.id = "abc123"
        comment.body = "some comment text"

        shredder._remove_comment(comment)

        comment.edit.assert_not_called()

    @patch('shreddit.shredder.praw.Reddit')
    def test_remove_comment_edits_when_replacement_set(self, mock_reddit):
        """With replacement_format "dot" the comment is edited to the replacement first."""
        mock_reddit.return_value.user.me.return_value = Mock(name="testuser")
        shredder = Shredder(_make_config(replacement_format="dot", trial_run=False), "default")

        comment = Mock()
        comment.subreddit = "test_subreddit"
        comment.id = "abc123"
        comment.body = "some comment text"

        shredder._remove_comment(comment)

        comment.edit.assert_called_once_with(".")

    @patch('shreddit.shredder.praw.Reddit')
    def test_remove_comment_trial_run_does_not_edit(self, mock_reddit):
        """A trial run must not edit the comment even when a replacement format is set."""
        mock_reddit.return_value.user.me.return_value = Mock(name="testuser")
        shredder = Shredder(_make_config(replacement_format="dot", trial_run=True), "default")

        comment = Mock()
        comment.subreddit = "test_subreddit"
        comment.id = "abc123"
        comment.body = "some comment text"

        shredder._remove_comment(comment)

        comment.edit.assert_not_called()

    @patch('shreddit.shredder.time.sleep')
    @patch('shreddit.shredder.praw.Reddit')
    def test_remove_deletes_and_sleeps_between_items(self, mock_reddit, mock_sleep):
        """Each removal deletes the item and pauses for a random delay in the configured range."""
        mock_reddit.return_value.user.me.return_value = Mock(name="testuser")
        shredder = Shredder(_make_config(remove_delay_range=[1, 2]), "default")

        item = Mock()
        shredder._remove(item)

        item.delete.assert_called_once()
        mock_sleep.assert_called_once()
        delay = mock_sleep.call_args[0][0]
        assert 1 <= delay <= 2

    @patch('shreddit.shredder.time.sleep')
    @patch('shreddit.shredder.praw.Reddit')
    def test_remove_trial_run_does_not_delete_or_sleep(self, mock_reddit, mock_sleep):
        """A trial run must not delete anything or pause between items."""
        mock_reddit.return_value.user.me.return_value = Mock(name="testuser")
        shredder = Shredder(_make_config(trial_run=True, remove_delay_range=[1, 2]), "default")

        item = Mock()
        shredder._remove(item)

        item.delete.assert_not_called()
        mock_sleep.assert_not_called()

    @patch('shreddit.shredder.praw.Reddit')
    def test_remove_delay_scalar_normalized_to_range(self, mock_reddit):
        """A scalar remove_delay_range is treated as a fixed delay."""
        mock_reddit.return_value.user.me.return_value = Mock(name="testuser")
        shredder = Shredder(_make_config(remove_delay_range=3), "default")

        assert shredder._remove_delay_range == (3, 3)
