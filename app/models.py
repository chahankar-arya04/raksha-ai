from app import db

class ThreatLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    time = db.Column(db.String(100))
    event = db.Column(db.String(200))
    app = db.Column(db.String(100))

    def to_dict(self):
        return {
            'time': self.time,
            'event': self.event,
            'app': self.app
        }
