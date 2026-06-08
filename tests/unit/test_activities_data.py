"""Unit tests for activities data structure and validation."""

from src.app import activities


class TestActivitiesDataStructure:
    """Tests for the activities data structure and initialization."""

    def test_activities_is_dict(self):
        """Activities should be a dictionary."""
        assert isinstance(activities, dict)

    def test_activities_not_empty(self):
        """Activities dictionary should not be empty."""
        assert len(activities) > 0

    def test_all_activities_have_required_fields(self):
        """Each activity should have all required fields."""
        required_fields = {"description", "schedule", "max_participants", "participants"}
        
        for activity_name, activity_data in activities.items():
            assert isinstance(activity_name, str)
            assert isinstance(activity_data, dict)
            assert required_fields.issubset(activity_data.keys()), \
                f"Activity '{activity_name}' missing required fields"

    def test_activity_description_is_string(self):
        """Each activity's description should be a string."""
        for activity_name, activity_data in activities.items():
            assert isinstance(activity_data["description"], str), \
                f"Activity '{activity_name}' has non-string description"

    def test_activity_schedule_is_string(self):
        """Each activity's schedule should be a string."""
        for activity_name, activity_data in activities.items():
            assert isinstance(activity_data["schedule"], str), \
                f"Activity '{activity_name}' has non-string schedule"

    def test_activity_max_participants_is_positive_integer(self):
        """Each activity's max_participants should be a positive integer."""
        for activity_name, activity_data in activities.items():
            assert isinstance(activity_data["max_participants"], int), \
                f"Activity '{activity_name}' has non-integer max_participants"
            assert activity_data["max_participants"] > 0, \
                f"Activity '{activity_name}' has non-positive max_participants"

    def test_activity_participants_is_list(self):
        """Each activity's participants should be a list."""
        for activity_name, activity_data in activities.items():
            assert isinstance(activity_data["participants"], list), \
                f"Activity '{activity_name}' has non-list participants"

    def test_activity_participants_is_list_of_strings(self):
        """Each activity's participants should contain email strings."""
        for activity_name, activity_data in activities.items():
            participants = activity_data["participants"]
            for participant in participants:
                assert isinstance(participant, str), \
                    f"Activity '{activity_name}' has non-string participant"

    def test_expected_activities_exist(self):
        """All expected activities should exist."""
        expected_activities = [
            "Chess Club", "Programming Class", "Gym Class", "Basketball Team",
            "Swimming Club", "Art Club", "Drama Society", "Debate Team", "Science Club"
        ]
        for activity_name in expected_activities:
            assert activity_name in activities, \
                f"Expected activity '{activity_name}' not found"

    def test_activity_names_are_strings(self):
        """All activity names should be non-empty strings."""
        for activity_name in activities.keys():
            assert isinstance(activity_name, str)
            assert len(activity_name) > 0
