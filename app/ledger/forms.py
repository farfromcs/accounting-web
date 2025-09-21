from flask_wtf import FlaskForm
from wtforms import DecimalField, SelectField, StringField, BooleanField, SubmitField
from wtforms.validators import DataRequired, NumberRange


class TxnForm(FlaskForm):
    amount = DecimalField("Amount", validators=[DataRequired(), NumberRange(min=0.01)])
    category = SelectField("Category", choices=[
        ("food", "Food"),
        ("transport", "Transport"),
        ("salary", "Salary"),
        ("other", "Other")
    ], validators=[DataRequired()])
    note = StringField("Note")
    is_income = BooleanField("Is Income", default=False)
    submit = SubmitField("Add Transaction")


class BudgetForm(FlaskForm):
    category = SelectField("Category", choices=[
        ("food", "Food"),
        ("transport", "Transport"),
        ("salary", "Salary"),
        ("other", "Other")
    ], validators=[DataRequired()])
    amount = DecimalField("Amount", validators=[DataRequired(), NumberRange(min=0.01)])
    submit = SubmitField("Set Budget")
