"""Integration tests for FastAPI endpoints."""

import pytest


class TestRootEndpoint:
    """Tests for the root endpoint."""

    def test_root_redirects_to_static_index(self, client):
        """GET / should redirect to /static/index.html."""
        response = client.get("/", follow_redirects=False)
        assert response.status_code == 307
        assert "/static/index.html" in response.headers["location"]


class TestActivitiesEndpoint:
    """Tests for the /activities endpoint."""

    def test_get_all_activities_success(self, client):
        """GET /activities should return all activities with correct structure."""
        response = client.get("/activities")
        assert response.status_code == 200
        activities = response.json()
        
        # Verify it's a dictionary
        assert isinstance(activities, dict)
        
        # Verify contains expected activities
        expected_activities = [
            "Chess Club", "Programming Class", "Gym Class", "Basketball Team",
            "Swimming Club", "Art Club", "Drama Society", "Debate Team", "Science Club"
        ]
        for activity_name in expected_activities:
            assert activity_name in activities
        
        # Verify activity structure
        for activity_name, activity_data in activities.items():
            assert "description" in activity_data
            assert "schedule" in activity_data
            assert "max_participants" in activity_data
            assert "participants" in activity_data
            assert isinstance(activity_data["participants"], list)
            assert isinstance(activity_data["max_participants"], int)

    def test_get_activities_returns_non_empty_list(self, client):
        """GET /activities should return at least 9 activities."""
        response = client.get("/activities")
        activities = response.json()
        assert len(activities) >= 9


class TestSignupEndpoint:
    """Tests for POST /activities/{activity_name}/signup endpoint."""

    def test_signup_valid_activity_and_email(self, client):
        """POST signup should successfully sign up a user for a valid activity."""
        response = client.post(
            "/activities/Chess Club/signup",
            params={"email": "alice@example.com"}
        )
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "alice@example.com" in data["message"]
        assert "Chess Club" in data["message"]

    def test_signup_adds_email_to_participants(self, client):
        """POST signup should add the email to the activity's participants list."""
        email = "bob@example.com"
        
        # Get activities before signup
        response_before = client.get("/activities")
        activities_before = response_before.json()
        participants_before = activities_before["Programming Class"]["participants"].copy()
        
        # Perform signup
        client.post(
            "/activities/Programming Class/signup",
            params={"email": email}
        )
        
        # Get activities after signup
        response_after = client.get("/activities")
        activities_after = response_after.json()
        participants_after = activities_after["Programming Class"]["participants"]
        
        # Verify email was added
        assert email in participants_after
        assert email not in participants_before

    def test_signup_nonexistent_activity_returns_404(self, client):
        """POST signup to non-existent activity should return 404."""
        response = client.post(
            "/activities/Nonexistent Club/signup",
            params={"email": "user@example.com"}
        )
        assert response.status_code == 404

    def test_signup_missing_email_parameter(self, client):
        """POST signup without email parameter should fail."""
        response = client.post("/activities/Chess Club/signup")
        assert response.status_code in [400, 422]  # Missing required query param


class TestUnregisterEndpoint:
    """Tests for DELETE /activities/{activity_name}/participants endpoint."""

    def test_unregister_valid_activity_and_email(self, client):
        """DELETE should successfully unregister a user from an activity."""
        activity_name = "Basketball Team"
        email = "charlie@example.com"
        
        # First signup
        client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Then unregister
        response = client.delete(
            f"/activities/{activity_name}/participants",
            params={"email": email}
        )
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert email in data["message"]
        assert activity_name in data["message"]

    def test_unregister_removes_email_from_participants(self, client):
        """DELETE should remove the email from the activity's participants list."""
        activity_name = "Swimming Club"
        email = "diana@example.com"
        
        # Signup
        client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        
        # Verify email is in participants
        response = client.get("/activities")
        activities = response.json()
        assert email in activities[activity_name]["participants"]
        
        # Unregister
        client.delete(
            f"/activities/{activity_name}/participants",
            params={"email": email}
        )
        
        # Verify email is removed
        response = client.get("/activities")
        activities = response.json()
        assert email not in activities[activity_name]["participants"]

    def test_unregister_nonexistent_activity_returns_404(self, client):
        """DELETE from non-existent activity should return 404."""
        response = client.delete(
            "/activities/Nonexistent Club/participants",
            params={"email": "user@example.com"}
        )
        assert response.status_code == 404

    def test_unregister_missing_email_parameter(self, client):
        """DELETE without email parameter should fail."""
        response = client.delete("/activities/Chess Club/participants")
        assert response.status_code in [400, 422]  # Missing required query param


class TestEndpointIntegration:
    """Integration tests across multiple endpoints."""

    def test_full_signup_unregister_flow(self, client):
        """Test complete flow: signup, verify, unregister, verify removed."""
        activity = "Art Club"
        email = "eve@example.com"
        
        # Step 1: Signup
        signup_response = client.post(
            f"/activities/{activity}/signup",
            params={"email": email}
        )
        assert signup_response.status_code == 200
        
        # Step 2: Verify in participants
        activities = client.get("/activities").json()
        assert email in activities[activity]["participants"]
        
        # Step 3: Unregister
        unregister_response = client.delete(
            f"/activities/{activity}/participants",
            params={"email": email}
        )
        assert unregister_response.status_code == 200
        
        # Step 4: Verify removed from participants
        activities = client.get("/activities").json()
        assert email not in activities[activity]["participants"]
