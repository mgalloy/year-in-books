import datetime
import unittest
from collections import Counter

import matplotlib.dates as mdates
from matplotlib.figure import Figure

from books import display_timeline, get_styles


class TimelineTest(unittest.TestCase):
    def test_one_bin_per_calendar_day(self):
        for year in (2024, 2025):
            with self.subTest(year=year):
                finished = [datetime.date(year, 1, 1),
                            datetime.date(year, 12, 30),
                            datetime.date(year, 12, 31),
                            datetime.date(year, 12, 31)]
                if year == 2024:
                    finished.append(datetime.date(year, 2, 29))
                catalog = {"books": {i: {"finished": day}
                                     for i, day in enumerate(finished)}}
                fig = Figure()
                display_timeline(fig, catalog, get_styles())

                bars = fig.axes[0].patches
                counts = Counter(finished)
                day = datetime.date(year, 1, 1)
                for bar in bars:
                    self.assertEqual(bar.get_x(), mdates.date2num(day))
                    self.assertEqual(bar.get_width(), 1)
                    self.assertEqual(bar.get_height(), counts[day])
                    day += datetime.timedelta(days=1)
                self.assertEqual(day, datetime.date(year + 1, 1, 1))
