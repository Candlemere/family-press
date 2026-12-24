import datetime as dt
import json
import unittest
from layouts import read
from bulletin import schedule
from sister import outside

class PressTests(unittest.TestCase):
    def test_boundaries(self):
        sample=json.loads(read("sister.json"))
        for patch in [dict(approved=False),dict(approved="false"),dict(audience="family"),dict(diary="secret")]:
            with self.assertRaises(ValueError):
                outside({**sample,**patch})
        self.assertIn("&lt;script&gt;",outside({**sample,"title":"<script>"}))

    def test_week_change(self):
        issue=json.loads(read("issue.json"))
        start=dt.date.fromisoformat(issue["start"])
        for week in range(3):
            result=schedule(issue,start+dt.timedelta(weeks=week),False)
            first=result.split('data-label="Reads first">')[1].split('<')[0]
            self.assertEqual(first,issue["readers"][week])

