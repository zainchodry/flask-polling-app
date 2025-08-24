from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from sqlalchemy import func
from app.models import *
from app.forms import PollForm

polls_bp = Blueprint('polls', __name__, template_folder='../templates')


@polls_bp.route('/')
def index():
    polls = Poll.query.order_by(Poll.created_at.desc()).all()
    return render_template('index.html', polls=polls)


@polls_bp.route('/polls/create', methods=['GET', 'POST'])
@login_required
def create():
    form = PollForm()
    if form.validate_on_submit():
        poll = Poll(
            question=form.question.data,
            created_by=current_user.id,
            expires_at=form.expires_at.data
        )
        db.session.add(poll)
        lines = [o.strip() for o in form.options.data.splitlines() if o.strip()]
        if len(lines) < 2:
            flash('Please provide at least two options.', 'danger')
            return render_template('poll_create.html', form=form)
        for text in lines:
            db.session.add(Option(text=text, poll=poll))
        db.session.commit()
        flash('Poll created successfully.', 'success')
        return redirect(url_for('polls.detail', poll_id=poll.id))
    return render_template('poll_create.html', form=form)


@polls_bp.route('/polls/<int:poll_id>')
@login_required
def detail(poll_id):
    poll = Poll.query.get_or_404(poll_id)
    voted = Vote.query.filter_by(user_id=current_user.id, poll_id=poll.id).first()
    total_votes = db.session.query(func.count(Vote.id)).filter(Vote.poll_id == poll.id).scalar()
    options = Option.query.filter_by(poll_id=poll.id).all()
    return render_template('poll_detail.html', poll=poll, options=options, voted=voted, total_votes=total_votes)


@polls_bp.route('/polls/<int:poll_id>/vote', methods=['POST'])
@login_required
def vote(poll_id):
    poll = Poll.query.get_or_404(poll_id)
    if Vote.query.filter_by(user_id=current_user.id, poll_id=poll.id).first():
        flash('You have already voted on this poll.', 'warning')
        return redirect(url_for('polls.detail', poll_id=poll.id))

    option_id = request.form.get('option')
    option = Option.query.filter_by(id=option_id, poll_id=poll.id).first()
    if not option:
        flash('Invalid option selected.', 'danger')
        return redirect(url_for('polls.detail', poll_id=poll.id))

    vote = Vote(user_id=current_user.id, poll_id=poll.id, option_id=option.id)
    db.session.add(vote)
    db.session.commit()
    flash('Vote submitted successfully!', 'success')
    return redirect(url_for('polls.detail', poll_id=poll.id))
