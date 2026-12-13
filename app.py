"""Standalone synthetic portfolio demonstration."""
import json

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

@dataclass
class Incident:
    key: str
    created: datetime
    priority: str = 'normal'
    acknowledged: bool = False
    closed: bool = False
    escalated: bool = False
    def due(self): return self.created + timedelta(minutes=15 if self.priority=='high' else 60)
    def escalate(self, at):
        if at >= self.due() and not (self.acknowledged or self.closed or self.escalated):
            self.escalated=True; return {'incident':self.key,'action':'escalate','at':at.isoformat()}
        return None

def demo():
    t=datetime(2026,1,1,tzinfo=timezone.utc); item=Incident('DEMO-01',t,'high'); return item.escalate(t+timedelta(minutes=20))

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
