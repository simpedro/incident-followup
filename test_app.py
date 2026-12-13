import unittest

from app import Incident
from datetime import datetime, timedelta, timezone
class TestDemo(unittest.TestCase):
    def test_escalation(self):
        t=datetime(2026,1,1,tzinfo=timezone.utc); i=Incident('A',t,'high'); self.assertIsNone(i.escalate(t)); self.assertIsNotNone(i.escalate(t+timedelta(minutes=15))); self.assertIsNone(i.escalate(t+timedelta(hours=1))); j=Incident('B',t,acknowledged=True); self.assertIsNone(j.escalate(t+timedelta(hours=1)))
