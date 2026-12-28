# Controller: принимает запросы, вызывает модель, передаёт данные в шаблон
from flask import Flask, render_template, request, redirect
from models import db, Message
from llm import ask

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///chat.db'
db.init_app(app)
with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def index():
    error, text = None, request.form.get('text', '').strip()
    if request.method == 'POST' and text:
        history = [{'role': m.role, 'content': m.content} for m in Message.query.order_by(Message.id)]
        try:
            answer = ask(history + [{'role': 'user', 'content': text}])
            db.session.add_all([Message(role='user', content=text), Message(role='assistant', content=answer)])
            db.session.commit()
            return redirect('/')
        except Exception as e:
            error = f'Модель недоступна: {e}'
    return render_template('index.html', messages=Message.query.order_by(Message.id), error=error)

if __name__ == '__main__':
    app.run(debug=True)
