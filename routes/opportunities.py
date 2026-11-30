"""Opportunity discovery and detail routes."""

from flask import Blueprint, render_template, request
from models import db, Opportunity
from utils.helpers import (build_opportunity_query, get_unique_filter_values,
                           get_deadline_status, format_date, get_category_display)


opportunities_bp = Blueprint('opportunities', __name__)


@opportunities_bp.route('/opportunities')
def list_opportunities():
    """List opportunities with search and filter functionality."""
    # Extract filter parameters from request.
    filters = {
        'q': request.args.get('q', '').strip(),
        'category': request.args.get('category', ''),
        'grade': request.args.get('grade', ''),
        'country': request.args.get('country', ''),
        'deadline_before': request.args.get('deadline_before', '')
    }

    # Build and execute query.
    query = build_opportunity_query(filters)
    opportunities = query.all()

    # Add deadline status for each opportunity.
    for opp in opportunities:
        opp.deadline_status = get_deadline_status(opp.deadline)

    # Get unique values for filter dropdowns.
    filter_values = get_unique_filter_values()

    return render_template('opportunities.html',
                           opportunities=opportunities,
                           filters=filters,
                           filter_values=filter_values,
                           format_date=format_date,
                           get_category_display=get_category_display)


@opportunities_bp.route('/opportunity/<int:opportunity_id>')
def opportunity_detail(opportunity_id):
    """Display detailed view of a single opportunity."""
    opportunity = Opportunity.query.get_or_404(opportunity_id)
    opportunity.deadline_status = get_deadline_status(opportunity.deadline)

    return render_template('opportunity_detail.html',
                           opportunity=opportunity,
                           format_date=format_date,
                           get_category_display=get_category_display)