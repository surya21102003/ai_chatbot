
import cohere
from flask import Flask, render_template, request, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)  # Set a secret key for CSRF protection


class Form(FlaskForm):
    text = StringField('Enter text to search', validators=[DataRequired()])
    submit = SubmitField('Submit')


@app.route('/', methods=['GET', 'POST'])
def home():
    form = Form()
    # Replace 'YOUR_API_KEY' with your actual Cohere API key
    co = cohere.Client('YOUR_API_KEY')

    if form.validate_on_submit():
        text = form.text.data
        
        try:
            # Using the new Chat API instead of the deprecated Generate API
            response = co.chat(
                model="command-r-plus",  # You can use other models like "command", "command-r", etc.
                message=text,
                temperature=0.9,
                max_tokens=300
            )
            
            output = response.text
            return render_template('home.html', form=form, output=output)
            
        except Exception as e:
            error_message = f"Error: {str(e)}"
            return render_template('home.html', form=form, output=error_message)

    return render_template('home.html', form=form, output=None)


if __name__ == "__main__":
    app.run(debug=True)
"""
import cohere
from flask import Flask, render_template, request, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)  # Set a secret key for CSRF protection


class Form(FlaskForm):
    text = StringField('Enter text to search', validators=[DataRequired()])
    submit = SubmitField('Submit')


@app.route('/', methods=['GET', 'POST'])
def home():
    form = Form()
    co = cohere.Client('AY59U6svceuDUmnF6utQsGOVYkP1YbYlyhVDOC04')

    if form.validate_on_submit():
        text = form.text.data
        response = co.generate(
            model='command-nightly',
            prompt=text,
            max_tokens=300,
            temperature=0.9,
            k=0,
            p=0.75,
            stop_sequences=[],
            return_likelihoods='NONE'
        )
        output = response.generations[0].text
        return render_template('home.html', form=form, output=output)

    return render_template('home.html', form=form, output=None)


if __name__ == "__main__":
    app.run(debug=True)

    """