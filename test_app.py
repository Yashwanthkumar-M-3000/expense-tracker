from tracker import create_app


def test_add_and_delete(tmp_path):
    client = create_app(str(tmp_path / "t.db")).test_client()
    good = {"title": "Bus pass", "category": "Travel", "amount": "250", "spent_on": "2027-01-19"}
    page = client.post("/add", data=good, follow_redirects=True).get_data(as_text=True)
    assert "Bus pass" in page and "250.00" in page
    page = client.post("/add", data={**good, "amount": "-5"}, follow_redirects=True).get_data(as_text=True)
    assert "Amount must be" in page
    page = client.post("/delete/1", follow_redirects=True).get_data(as_text=True)
    assert "No expenses yet" in page
