from datetime import date

CATEGORIES = ["Food", "Travel", "Study", "Bills", "Other"]


def parse_expense(form):
    """Return clean values or raise ValueError."""
    title = form.get("title", "").strip()
    category = form.get("category", "")
    if not title:
        raise ValueError("Title is required")
    if category not in CATEGORIES:
        raise ValueError("Pick a category from the list")
    try:
        amount = float(form.get("amount", ""))
    except ValueError:
        raise ValueError("Amount must be a number")
    if not 0 < amount <= 10_000_000:
        raise ValueError("Amount must be between 0 and 1 crore")
    try:
        spent_on = date.fromisoformat(form.get("spent_on", "")).isoformat()
    except ValueError:
        raise ValueError("Pick a valid date")
    return title[:60], category, amount, spent_on
