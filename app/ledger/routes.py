from datetime import datetime
from flask import render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from sqlalchemy import func
from app.models import db, Txn, Budget
from app.ledger.forms import TxnForm, BudgetForm
from app.ledger import bp


@bp.route("/")
@login_required
def index():
    selected_month = request.args.get("month", datetime.now().strftime("%Y-%m"))
    txns = Txn.query.filter_by(user_id=current_user.id).filter(
        func.strftime("%Y-%m", Txn.ts) == selected_month
    ).order_by(Txn.ts.desc()).all()
    
    form = TxnForm()
    return render_template("ledger.html", txns=txns, month=selected_month, form=form)


@bp.route("/txn/add", methods=["POST"])
@login_required
def add_txn():
    form = TxnForm()
    if form.validate_on_submit():
        amount_cents = int(form.amount.data * 100)
        txn = Txn(
            user_id=current_user.id,
            amount_cents=amount_cents,
            category=form.category.data.lower(),
            note=form.note.data,
            is_income=form.is_income.data
        )
        db.session.add(txn)
        db.session.commit()
        flash("Transaction added successfully!", "success")
    
    return redirect(url_for("ledger.index"))


@bp.route("/report")
@login_required
def report():
    selected_month = request.args.get("month", datetime.now().strftime("%Y-%m"))
    
    # Get total income and expenses
    income_result = db.session.query(func.sum(Txn.amount_cents)).filter(
        Txn.user_id == current_user.id,
        Txn.is_income == True,
        func.strftime("%Y-%m", Txn.ts) == selected_month
    ).scalar() or 0
    
    expense_result = db.session.query(func.sum(Txn.amount_cents)).filter(
        Txn.user_id == current_user.id,
        Txn.is_income == False,
        func.strftime("%Y-%m", Txn.ts) == selected_month
    ).scalar() or 0
    
    # Get expenses by category
    category_results = db.session.query(
        Txn.category,
        func.sum(Txn.amount_cents).label("total")
    ).filter(
        Txn.user_id == current_user.id,
        Txn.is_income == False,
        func.strftime("%Y-%m", Txn.ts) == selected_month
    ).group_by(Txn.category).all()
    
    by_category = {cat: total for cat, total in category_results}
    
    return jsonify({
        "total_income_cents": income_result,
        "total_expense_cents": expense_result,
        "net_cents": income_result - expense_result,
        "by_category": by_category
    })


@bp.route("/budget")
@login_required
def budget():
    budgets = Budget.query.filter_by(user_id=current_user.id).all()
    
    # Calculate spent amounts for each budget category
    selected_month = datetime.now().strftime("%Y-%m")
    budget_data = []
    
    for budget in budgets:
        spent_result = db.session.query(func.sum(Txn.amount_cents)).filter(
            Txn.user_id == current_user.id,
            Txn.category == budget.category,
            Txn.is_income == False,
            func.strftime("%Y-%m", Txn.ts) == selected_month
        ).scalar() or 0
        
        spent_percentage = (spent_result / budget.amount_cents * 100) if budget.amount_cents > 0 else 0
        
        budget_data.append({
            "budget": budget,
            "spent_cents": spent_result,
            "spent_percentage": spent_percentage
        })
    
    form = BudgetForm()
    return render_template("budget.html", budget_data=budget_data, form=form)


@bp.route("/budget/set", methods=["POST"])
@login_required
def set_budget():
    form = BudgetForm()
    if form.validate_on_submit():
        amount_cents = int(form.amount.data * 100)
        
        # Upsert budget
        budget = Budget.query.filter_by(
            user_id=current_user.id,
            category=form.category.data.lower()
        ).first()
        
        if budget:
            budget.amount_cents = amount_cents
        else:
            budget = Budget(
                user_id=current_user.id,
                category=form.category.data.lower(),
                amount_cents=amount_cents
            )
            db.session.add(budget)
        
        db.session.commit()
        flash("Budget set successfully!", "success")
    
    return redirect(url_for("ledger.budget"))
