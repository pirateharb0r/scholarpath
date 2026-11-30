"""Main routes for ScholarPath dashboard and home page."""

from datetime import date, timedelta
from flask import Blueprint, render_template
from models import db, Opportunity
from utils.helpers import get_deadline_status, format_date


main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    """Dashboard homepage with featured opportunities, recent additions,
    upcoming deadlines, and statistics."""
    # Featured opportunities (is_featured=True), limit 4.
    featured = Opportunity.query.filter_by(is_featured=True).order_by(
        Opportunity.deadline.asc()
    ).limit(4).all()

    # Recently added opportunities, limit 5.
    recent = Opportunity.query.order_by(
        Opportunity.created_at.desc()
    ).limit(5).all()

    # Upcoming deadlines (not expired), limit 5.
    from datetime import date
    today = date.today()
    upcoming = Opportunity.query.filter(
        Opportunity.deadline >= today
    ).order_by(
        Opportunity.deadline.asc()
    ).limit(5).all()

    # Statistics.
    total_opportunities = Opportunity.query.count()
    total_scholarships = Opportunity.query.filter_by(category='scholarship').count()
    total_competitions = Opportunity.query.filter_by(category='competition').count()
    total_exchanges = Opportunity.query.filter_by(category='exchange').count()
    total_summer = Opportunity.query.filter_by(category='summer').count()
    total_courses = Opportunity.query.filter_by(category='course').count()

    # Expiring soon (within 30 days).
    thirty_days_later = today + timedelta(days=30)
    expiring_soon = Opportunity.query.filter(
        Opportunity.deadline >= today,
        Opportunity.deadline <= thirty_days_later
    ).count()

    stats = {
        'total': total_opportunities,
        'scholarships': total_scholarships,
        'competitions': total_competitions,
        'exchanges': total_exchanges,
        'summer': total_summer,
        'courses': total_courses,
        'expiring_soon': expiring_soon
    }

    # Add deadline status to upcoming opportunities for template.
    for opp in upcoming:
        opp.deadline_status = get_deadline_status(opp.deadline)

    return render_template('index.html',
                           featured=featured,
                           recent=recent,
                           upcoming=upcoming,
                           stats=stats,
                           format_date=format_date)


@main_bp.route('/about')
def about():
    """About page with information about ScholarPath."""
    return render_template('about.html')