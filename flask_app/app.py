from datetime import datetime
import os
import importlib
import pkgutil
from flask import Flask, request, render_template, jsonify

# Python 3.14 may not expose pkgutil.get_loader; monkeypatch a compatible shim
if not hasattr(pkgutil, "get_loader"):
    def _get_loader(name):
        try:
            m = importlib.import_module(name)
        except Exception:
            return None
        class _Loader:
            def is_package(self, fullname=None):
                return hasattr(m, "__path__")
            def get_filename(self, fullname=None):
                return getattr(m, "__file__", None)
        return _Loader()
    pkgutil.get_loader = _get_loader
from flask_sqlalchemy import SQLAlchemy

root = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, static_folder="static", template_folder="templates", root_path=root)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///data.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Machine(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    status = db.Column(db.String(50), nullable=False, default="Unknown")
    product = db.Column(db.String(100), nullable=True)
    customer = db.Column(db.String(100), nullable=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "name": self.name,
            "status": self.status,
            "product": self.product,
            "customer": self.customer,
            "updated_at": self.updated_at.isoformat(),
        }

with app.app_context():
    db.create_all()

@app.route("/api/machine", methods=["POST"])
def api_machine():
    data = request.get_json()
    if not data or "name" not in data:
        return jsonify({"error": "Invalid payload"}), 400

    machine = Machine.query.filter_by(name=data["name"]).first()
    if not machine:
        machine = Machine(name=data["name"])

    # update values if provided
    machine.status = data.get("status", machine.status)
    machine.product = data.get("product", machine.product)
    machine.customer = data.get("customer", machine.customer)
    machine.updated_at = datetime.utcnow()

    db.session.add(machine)
    db.session.commit()
    return jsonify({"success": True, "machine": machine.to_dict()})

@app.route("/")
def dashboard():
    machines = Machine.query.order_by(Machine.name).all()
    return render_template("dashboard.html", machines=machines)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
