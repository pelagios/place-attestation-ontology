#!/usr/bin/env python3
"""A day in the Julian calendar as PLATO stores it: in the Gregorian calendar, carried back before 1582.

PLATO's dates are strict ISO 8601, whose days are Gregorian even before that calendar existed (the
"proleptic" Gregorian calendar), and whose years have a year 0 (0000 is 1 BCE, -0499 is 500 BCE). A
source dated in the Julian calendar, as English sources are until 2 September 1752, has its day
converted, and its own wording kept in sourceLabel.

    python3 scripts/gregorian_days.py 1215-06-15          # -> 1215-06-22
    python3 scripts/gregorian_days.py --back 1215-06-22   # -> 1215-06-15
    python3 scripts/gregorian_days.py --test
    python3 scripts/gregorian_days.py --shift FILE…       # every YYYY-MM-DD in the files, Julian to Gregorian, in place

Years are ISO 8601's in both calendars (the Julian calendar carried back too: its leap years are 0, -4, -8…).
The year is taken to begin on 1 January: a date in a year begun on 25 March must be given its historical
year first. The arithmetic is the Julian Day Number's (Richards, in the Explanatory Supplement to the
Astronomical Almanac, 3rd ed., 2013, section 15.11), in whole numbers throughout.
"""
import re
import sys

DATE = re.compile(r'^(-?\d{4,})-(\d{2})-(\d{2})$')


def _jdn(y, m, d, gregorian):
    a = (14 - m) // 12
    yy, mm = y + 4800 - a, m + 12 * a - 3
    n = d + (153 * mm + 2) // 5 + 365 * yy + yy // 4
    return n - yy // 100 + yy // 400 - 32045 if gregorian else n - 32083


def _date(jdn, gregorian):
    if gregorian:
        a = jdn + 32044
        b = (4 * a + 3) // 146097
        c = a - 146097 * b // 4
    else:
        b, c = 0, jdn + 32082
    d = (4 * c + 3) // 1461
    e = c - 1461 * d // 4
    m = (5 * e + 2) // 153
    return 100 * b + d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1


def _days_in(y, m, gregorian):
    leap = y % 4 == 0 and (not gregorian or y % 100 != 0 or y % 400 == 0)
    return [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]


def _convert(iso, to_gregorian):
    m = DATE.match(iso)
    if not m:
        raise ValueError(f'{iso!r} is not a day written YYYY-MM-DD')
    y, mo, d = (int(x) for x in m.groups())
    if not (1 <= mo <= 12 and 1 <= d <= _days_in(y, mo, not to_gregorian)):
        raise ValueError(f'{iso!r} is not a day of the {"Julian" if to_gregorian else "Gregorian"} calendar')
    y2, m2, d2 = _date(_jdn(y, mo, d, not to_gregorian), to_gregorian)
    return f'{"-" if y2 < 0 else ""}{abs(y2):04d}-{m2:02d}-{d2:02d}'


def julian_to_gregorian(iso):
    """'1215-06-15' (Julian) -> '1215-06-22' (Gregorian, carried back)."""
    return _convert(iso, True)


def gregorian_to_julian(iso):
    """'1215-06-22' (Gregorian, carried back) -> '1215-06-15' (Julian)."""
    return _convert(iso, False)


# Julian, Gregorian: dated events, and the known difference between the calendars century by century, not this file's own arithmetic.
KNOWN = [
    ('1582-10-04', '1582-10-14'),   # the last Julian day at Rome; the next day was Friday 15 October 1582 (Inter gravissimas)
    ('1582-10-05', '1582-10-15'),
    ('1752-09-02', '1752-09-13'),   # the last Julian day in Britain; the next was 14 September (24 Geo. II c. 23)
    ('1752-09-03', '1752-09-14'),
    ('1700-02-28', '1700-03-10'),   # ten days apart until the Julian 29 February 1700, eleven after
    ('1700-02-29', '1700-03-11'),
    ('1700-03-01', '1700-03-12'),
    ('1918-01-31', '1918-02-13'),   # Russia: 31 January 1918 was followed by 14 February
    ('1917-10-25', '1917-11-07'),   # the October Revolution
    ('1066-10-14', '1066-10-20'),   # Hastings: six days apart in the eleventh century
    ('1215-06-15', '1215-06-22'),   # Magna Carta: seven days apart from 1 March 1200 to 28 February 1300
    ('1200-02-29', '1200-03-07'),
    ('1200-03-01', '1200-03-08'),
    ('1300-02-29', '1300-03-08'),
    ('1300-03-01', '1300-03-09'),
    ('0325-06-19', '0325-06-20'),   # one day apart at the Council of Nicaea
    ('0200-03-01', '0200-03-01'),   # the two calendars agree from 1 March 200 to 28 February 300
    ('0300-02-28', '0300-02-28'),
    ('0300-02-29', '0300-03-01'),
    ('0100-03-01', '0100-02-28'),   # and before that the Julian date is the later one
    ('0001-01-01', '0000-12-30'),   # 1 January 1 CE is two days earlier, in the year 0 (1 BCE)
    ('-0043-03-15', '-0043-03-13'),  # the Ides of March 44 BCE, in the Julian calendar carried back
    ('-4712-01-01', '-4713-11-24'),  # Julian Day Number 0
]


def test():
    assert _jdn(2000, 1, 1, True) == 2451545 and _jdn(-4712, 1, 1, False) == 0 and _jdn(1858, 11, 17, True) == 2400001
    for j, g in KNOWN:
        assert julian_to_gregorian(j) == g, (j, julian_to_gregorian(j), g)
        assert gregorian_to_julian(g) == j, (g, gregorian_to_julian(g), j)
    # Every day of both calendars comes back as it went, and the next day is the next day.
    last = None
    for n in range(_jdn(-600, 1, 1, True), _jdn(2100, 1, 1, True)):
        for greg in (True, False):
            y, m, d = _date(n, greg)
            assert 1 <= m <= 12 and 1 <= d <= _days_in(y, m, greg) and _jdn(y, m, d, greg) == n, (n, greg, y, m, d)
        g = '%s%04d-%02d-%02d' % (('-' if _date(n, True)[0] < 0 else ''), abs(_date(n, True)[0]), *_date(n, True)[1:])
        assert julian_to_gregorian(gregorian_to_julian(g)) == g
        assert last is None or g > last or g.startswith('-') or last.startswith('-')
        last = g
    for bad in ('1700-02-30', '1215-13-01', '1215-6-15', '1215'):
        try:
            julian_to_gregorian(bad)
        except ValueError:
            continue
        raise AssertionError(f'{bad} was taken')
    try:
        gregorian_to_julian('1700-02-29')
    except ValueError:
        pass
    else:
        raise AssertionError('29 February 1700 is not a Gregorian day')
    print(f'ok: {len(KNOWN)} known pairs both ways, and every day from -0600 to 2100')


def shift(paths):
    day = re.compile(r'(?<![\d-])(\d{4}-\d{2}-\d{2})(?![\d-]|T)')
    for p in paths:
        with open(p, encoding='utf-8', newline='') as f:
            text = f.read()
        out, n = day.subn(lambda m: julian_to_gregorian(m.group(1)), text)
        with open(p, 'w', encoding='utf-8', newline='') as f:
            f.write(out)
        print(f'{p}: {n} days')


if __name__ == '__main__':
    args = sys.argv[1:]
    if args == ['--test']:
        test()
    elif args[:1] == ['--shift'] and args[1:]:
        shift(args[1:])
    elif args[:1] == ['--back'] and len(args) == 2:
        print(gregorian_to_julian(args[1]))
    elif len(args) == 1 and not args[0].startswith('--'):
        print(julian_to_gregorian(args[0]))
    else:
        sys.exit(__doc__)
