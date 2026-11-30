"""Application checklist routes."""

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models import db, Opportunity, ChecklistItem
from utils.helpers import format_date


checklist_bp = Blueprint('checklist', __name__)


@checklist_bp.route('/checklist/<int:opportunity_id>')
def view_checklist(opportunity_id):
    """Display checklist for a specific opportunity."""
    user_id = session.get('user_id')
    if not user_id:
        flash('Session expired. Please refresh the page.', 'error')
        return redirect(url_for('opportunities.opportunity_detail', opportunity_id=opportunity_id))

    opportunity = Opportunity.query.get_or_404(opportunity_id)

    # Get checklist items for this user and opportunity.
    items = ChecklistItem.query.filter_by(
        user_id=user_id,
        opportunity_id=opportunity_id
    ).order_by(ChecklistItem.created_at.asc()).all()

    return render_template('checklist.html',
                           opportunity=opportunity,
                           items=items,
                           format_date=format_date)


@checklist_bp.route('/checklist/<int:opportunity_id>/add', methods=['POST'])
def add_checklist_item(opportunity_id):
    """Add a new checklist item."""
    user_id = session.get('user_id')
    if not user_id:
        flash('Session expired. Please refresh the page.', 'error')
        return redirect(url_for('opportunities.opportunity_detail', opportunity_id=opportunity_id))

    opportunity = Opportunity.query.get_or_404(opportunity_id)
    task_description = request.form.get('task_description', '').strip()

    if not task_description:
        flash('Task description cannot be empty.', 'error')
    elif len(task_description) > 300:
        flash('Task description is too long (maximum 300 characters).', 'error')
    else:
        item = ChecklistItem(
            user_id=user_id,
            opportunity_id=opportunity_id,
            task_description=task_description
        )
        db.session.add(item)
        db.session.commit()
        flash('Task added to checklist.', 'success')

    return redirect(url_for('checklist.view_checklist', opportunity_id=opportunity_id))


@checklist_bp.route('/checklist/<int:opportunity_id>/toggle/<int:item_id>', methods=['POST'])
def toggle_checklist_item(opportunity_id, item_id):
    """Toggle completion status of a checklist item."""
    user_id = session.get('user_id')
    if not user_id:
        flash('Session expired. Please refresh the page.', 'error')
        return redirect(url_for('opportunities.opportunity_detail', opportunity_id=opportunity_id))

    item = ChecklistItem.query.filter_by(
        id=item_id,
        user_id=user_id,
        opportunity_id=opportunity_id
    ).first_or_404()

    item.is_completed = not item.is_completed
    db.session.commit()

    status = 'completed' if item.is_completed else 'marked as pending'
    flash(f'Task {status}.', 'success')

    return redirect(url_for('checklist.view_checklist', opportunity_id=opportunity_id))


@checklist_bp.route('/checklist/<int:opportunity_id>/delete/<int:item_id>', methods=['POST'])
def delete_checklist_item(opportunity_id, item_id):
    """Delete a checklist item."""
    user_id = session.get('user_id')
    if not user_id:
        flash('Session expired. Please refresh the page.', 'error')
        return redirect(url_for('opportunities.opportunity_detail', opportunity_id=opportunity_id))

    item = ChecklistItem.query.filter_by(
        id=item_id,
        user_id=user_id,
        opportunity_id=opportunity_id
    ).first_or_404()

    db.session.delete(item)
    db.session.commit()
    flash('Task deleted.', 'success')

    return redirect(url_for('checklist.view_checklist', opportunity_id=opportunity_id))