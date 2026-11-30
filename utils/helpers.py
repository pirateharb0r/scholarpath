"""Helper functions for ScholarPath application."""

from datetime import date, timedelta
from flask import url_for


def get_deadline_status(deadline):
    """Determine urgency status of a deadline.

    Args:
        deadline: A date object representing the application deadline.

    Returns:
        Dictionary with status label and CSS class.
    """
    today = date.today()
    days_until = (deadline - today).days

    if days_until < 0:
        return {'label': 'Expired', 'class': 'deadline-expired'}
    elif days_until == 0:
        return {'label': 'Due Today', 'class': 'deadline-due-today'}
    elif days_until <= 7:
        return {'label': f'{days_until} Days Left', 'class': 'deadline-urgent'}
    elif days_until <= 30:
        return {'label': f'{days_until} Days Left', 'class': 'deadline-soon'}
    else:
        return {'label': f'{days_until} Days Left', 'class': 'deadline-normal'}


def format_date(date_obj):
    """Format date for display.

    Args:
        date_obj: A date object.

    Returns:
        Formatted string like 'March 15, 2027'.
    """
    if date_obj is None:
        return ''
    return date_obj.strftime('%B %d, %Y')


def get_category_display(category):
    """Convert category slug to display name.

    Args:
        category: Category string (e.g., 'scholarship').

    Returns:
        Human-readable category name.
    """
    categories = {
        'scholarship': 'Scholarship',
        'competition': 'Competition',
        'exchange': 'Exchange Program',
        'summer': 'Summer Program',
        'course': 'Free Course'
    }
    return categories.get(category, category.title())


def build_opportunity_query(filters):
    """Build SQLAlchemy query for opportunities based on filter parameters.

    Args:
        filters: Dictionary with keys q, category, grade, country, deadline_before.

    Returns:
        SQLAlchemy query object.
    """
    from models import Opportunity

    query = Opportunity.query

    # Keyword search across title and description.
    if filters.get('q'):
        search_term = f"%{filters['q']}%"
        query = query.filter(
            db.or_(
                Opportunity.title.ilike(search_term),
                Opportunity.description.ilike(search_term)
            )
        )

    # Category filter.
    if filters.get('category'):
        query = query.filter(Opportunity.category == filters['category'])

    # Grade level filter (matches if grade range contains the selected grade).
    if filters.get('grade'):
        query = query.filter(Opportunity.eligible_grades.ilike(f"%{filters['grade']}%"))

    # Country filter.
    if filters.get('country'):
        query = query.filter(Opportunity.country.ilike(f"%{filters['country']}%"))

    # Deadline before filter.
    if filters.get('deadline_before'):
        try:
            deadline_date = date.fromisoformat(filters['deadline_before'])
            query = query.filter(Opportunity.deadline <= deadline_date)
        except ValueError:
            pass  # Invalid date format, ignore filter.

    # Default ordering: featured first, then by deadline.
    query = query.order_by(
        Opportunity.is_featured.desc(),
        Opportunity.deadline.asc()
    )

    return query


def get_unique_filter_values():
    """Get unique values for filter dropdowns from database.

    Returns:
        Dictionary with lists of unique categories, grades, countries.
    """
    from models import db, Opportunity

    categories = [row[0] for row in
                  db.session.query(Opportunity.category).distinct().all()]

    # Extract unique grades from eligible_grades strings.
    all_grades = set()
    for row in db.session.query(Opportunity.eligible_grades).distinct().all():
        grades_str = row[0]
        # Parse grades like "9-12", "11-college", "college"
        parts = grades_str.replace(' ', '').split(',')
        for part in parts:
            all_grades.add(part)

    countries = [row[0] for row in
                 db.session.query(Opportunity.country).distinct().all()]

    return {
        'categories': sorted(categories),
        'grades': sorted(all_grades),
        'countries': sorted(countries)
    }


# Import db at module level for build_opportunity_query.
from models import db