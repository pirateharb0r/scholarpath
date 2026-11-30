"""Deadline tracker routes."""

from flask import Blueprint, render_template
from datetime import date, timedelta
from models import db, Opportunity
from utils.helpers import get_deadline_status, format_date, get_category_display


deadlines_bp = Blueprint('deadlines', __name__)


@deadlines_bp.route('/deadlines')
def deadline_tracker():
    """Display all opportunities sorted by deadline with urgency indicators."""
    today = date.today()

    # All non-expired opportunities ordered by deadline.
    opportunities = Opportunity.query.filter(
        Opportunity.deadline >= today
    ).order_by(
        Opportunity.deadline.asc()
    ).all()

    # Add deadline status for each.
    for opp in opportunities:
        opp.deadline_status = get_deadline_status(opp.deadline)

    # Group by urgency for template.
    urgent = [o for o in opportunities if o.deadline_status['class'] == 'deadline-urgent']
    due_today = [o for o in opportunities if o.deadline_status['class'] == 'deadline-due-today']
    soon = [o for o in opportunities if o.deadline_status['class'] == 'deadline-soon']
    later = [o for o in opportunities if o.deadline_status['class'] == 'deadline-normal']

    return render_template('deadlines.html',
                           urgent=urgent,
                           due_today=due_today,
                           soon=soon,
                           later=later,
                           format_date=format_date,
                           get_category_display=get_category_display)