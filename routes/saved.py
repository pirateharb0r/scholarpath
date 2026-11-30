"""Saved opportunities routes."""

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from datetime import date, timedelta
from models import db, Opportunity, SavedOpportunity
from utils.helpers import get_deadline_status


saved_bp = Blueprint('saved', __name__)


@saved_bp.route('/save/<int:opportunity_id>', methods=['POST'])
def save_opportunity(opportunity_id):
    """Save an opportunity for the current anonymous user."""
    user_id = session.get('user_id')
    if not user_id:
        flash('Session expired. Please refresh the page.', 'error')
        return redirect(url_for('opportunities.opportunity_detail', opportunity_id=opportunity_id))

    # Verify opportunity exists.
    opportunity = Opportunity.query.get_or_404(opportunity_id)

    # Check if already saved.
    existing = SavedOpportunity.query.filter_by(
        user_id=user_id,
        opportunity_id=opportunity_id
    ).first()

    if existing:
        flash('This opportunity is already saved.', 'info')
    else:
        saved = SavedOpportunity(user_id=user_id, opportunity_id=opportunity_id)
        db.session.add(saved)
        db.session.commit()
        flash('Opportunity saved successfully.', 'success')

    # Redirect back to referring page or detail page.
    return redirect(request.referrer or url_for('opportunities.opportunity_detail', opportunity_id=opportunity_id))


@saved_bp.route('/unsave/<int:opportunity_id>', methods=['POST'])
def unsave_opportunity(opportunity_id):
    """Remove a saved opportunity for the current anonymous user."""
    user_id = session.get('user_id')
    if not user_id:
        flash('Session expired. Please refresh the page.', 'error')
        return redirect(url_for('opportunities.opportunity_detail', opportunity_id=opportunity_id))

    saved = SavedOpportunity.query.filter_by(
        user_id=user_id,
        opportunity_id=opportunity_id
    ).first()

    if saved:
        db.session.delete(saved)
        db.session.commit()
        flash('Opportunity removed from saved list.', 'success')
    else:
        flash('Opportunity was not in your saved list.', 'info')

    return redirect(request.referrer or url_for('saved.saved_opportunities'))


@saved_bp.route('/saved')
def saved_opportunities():
    """Display all saved opportunities for the current user."""
    user_id = session.get('user_id')
    if not user_id:
        flash('Session expired. Please refresh the page.', 'error')
        return redirect(url_for('main.index'))

    # Query saved opportunities with joined opportunity data.
    saved_items = db.session.query(SavedOpportunity, Opportunity).join(
        Opportunity, SavedOpportunity.opportunity_id == Opportunity.id
    ).filter(SavedOpportunity.user_id == user_id).order_by(
        SavedOpportunity.saved_at.desc()
    ).all()

    # Attach deadline_status to each opportunity for template rendering.
    for saved_opp, opportunity in saved_items:
        opportunity.deadline_status = get_deadline_status(opportunity.deadline)

    return render_template('saved.html', saved_items=saved_items)