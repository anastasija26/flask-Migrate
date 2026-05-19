from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)

# Конфигурация БД (SQLite)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///notes.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Инициализация БД и миграций
db = SQLAlchemy(app)
migrate = Migrate(app, db)


# 1. Модель Notes
class Notes(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    text = db.Column(db.Text, nullable=True)
    subtitle = db.Column(db.String(200), nullable=True)

    def __repr__(self):
        return f"<Notes {self.title}>"


@app.route("/")
def blog():
    return render_template("blog.html")


@app.route("/notes", methods=["GET", "POST"])
def notes():
    # 3. Обработка формы и запись в БД
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        text = request.form.get("text", "").strip()
        subtitle = request.form.get("subtitle", "").strip() or None

        if title:
            note = Notes(title=title, text=text, subtitle=subtitle)
            db.session.add(note)
            db.session.commit()
        return redirect(url_for("notes"))

    # 4. Выгрузка данных из БД на страницу
    all_notes = Notes.query.all()
    return render_template("notes.html", notes=all_notes)


# 5–6. Чтобы добавить запись про 4‑ю тему перед началом приложения
with app.app_context():
    db.create_all()
    existing = Notes.query.filter_by(title="Тема 4 . Основы Flask-SQLAlchemy. Работа с базами данных в Flask").first()
    if not existing:
        note = Notes(
            title="Тема 4 . Основы Flask-SQLAlchemy. Работа с базами данных в Flask",
            text="Освоена работа с базами данных в Flask с использованием Flask-SQLAlchemy и Flask-Migrate. Создана модель Notes, добавлена колонка subtitle и выполнена миграция БД.",
            subtitle="Flask + SQLAlchemy + Flask-Migrate"
        )
        db.session.add(note)
        db.session.commit()

if __name__ == "__main__":
    app.run(debug=True)