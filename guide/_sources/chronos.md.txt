---
myst:
  html_meta:
    "description": >-
      Convert historical dates to modern ones: regnal years, saints' days and feasts, Old Style and New Style, and calendars from Hebrew to Japanese. Free, with the reasons shown.
    "property=og:description": >-
      Convert historical dates to modern ones: regnal years, saints' days and feasts, Old Style and New Style, and calendars from Hebrew to Japanese. Free, with the reasons shown.
---

# Reading historical dates: Chronos

A source seldom writes a date as a database wants it. A deed is given *on the
eve of St Bartholomew, in the twelfth year of Edward III*; a letter is dated
*10 February 1688*, when the year may or may not have changed on 1 January.
**Read a historical date** turns such words into the day or days they can
mean, says why, and says what it had to assume. Its own name is *Chronos*,
from the Greek for time.

It is one of the [PLATO tools](https://plato.pelagios.org/tools/). Open its
card under *Check and convert*, or go
[straight to it](https://plato.pelagios.org/tools/chronos/), where it opens on
today's date in every calendar it knows, without changing your own settings. It works in your
browser, and sends nothing anywhere.

## Three things it always does

- **It keeps your source's words.** A conversion stands beside them, and never
  replaces them.
- **It gives every reading.** Where the words fit several days, you see them
  all, and you choose. It does not pick one for you.
- **It refuses what it cannot read**, and says why. A refusal is an answer
  too: `3 September 1752` is refused because England had no such day.

## Periods are not dates

Chronos reads a date: a day, a month or a year. It does not read the name of a
period, such as "the Bronze Age" or "the Tang dynasty". For those, see
[PeriodO](https://perio.do), a gazetteer of periods as scholars have defined
them. PeriodO is a separate project, and Chronos is not part of it.

## Read one date

1. Type the date as your source has it, and press **Convert**.
2. Read the answer. The date comes first, with its weekday, as a historian
   writes it now. Then come the reasons, and **This answer assumes**, which
   lists what your source did not say.
3. If there are several readings, look in your source for what decides
   between them: a weekday, a place, the date of a reply.

| Your source | The answer |
|---|---|
| the eve of St Bartholomew, 12 Edward III | Sunday 23 August 1338, or Saturday 22 August: the feast was a Monday, and the vigil could then be kept on the Saturday |
| 10 February 1688 | Friday 10 February 1687/8, or Sunday 10 February 1688/9: the year may have begun on 1 January or on 25 March |
| 18 Brumaire an VIII | Saturday 9 November 1799 |
| 天正十年六月二日 | Thursday 21 June 1582 in Japan; or 17 June 1539, in an era of Vietnam with the same name |

**If you know more**, say so there: the place, the day on which the writer's
year began, or a year that the date leaves out. Each can take a reading away.

**Settings** has the place your sources come from. It is England until you
change it, and it settles which calendar was in use and when the year began,
when the date itself names no place and no ruler. You can also ask to see the
same day in other calendars, and in *regnal years*: the years of the kings, queens,
popes and emperors whose reigns held that day, such as `17 August, 12 Edward III`.
These choices are kept in your browser. **Today** asks for the day it is.

The address of the page keeps your question. Bookmark it, or use **Copy
link**, to come back to the same answer.

## The other ways to ask

- **Choose** lets you pick a ruler, a year of the reign, and a feast or a day
  of the month, from lists.
- **Calendar** shows a whole year with its feasts, its Easter, its regnal
  years, and the day on which it began where your sources come from.
- **Many dates** converts a list that you paste, one date to a line. The CSV
  file you save has one row for each reading.
- **Table** reads a column of dates in a table that you have already.

(chronos-table)=
## Read a column of dates in a table

1. Choose **Table**, and then your file: a CSV file, or a workbook (`.xlsx` or
   `.ods`).
2. Check the **Column of dates**. The tool finds the likely one.
3. Give the place, and the day on which the year began, if you know them for
   the whole table. If a column of your table says either for each row, open
   **If a column says this for each row** and name it.
4. Press **Read the column**.
5. Under **Which day is meant?**, choose a reading wherever the words fit
   several. A choice holds for every row with the same words and settings.
   **Any of these** covers all the readings, from the first day to the last.
   **Not settled** leaves the row without days.
6. Look at **Not read**, where each date that could not be read has its reason.
7. Press **Save the table (CSV)**.

You need not settle everything. What you leave is saved with no days, and with
the reason, so that you can find it again.

![A table read: two readings of 10 February 1688 to choose between, one date not read with its reason, and the first rows](_static/chronos-table.jpg)

**The table you save** is your own, with these columns after yours. If your
table has a column of the same name, the new one gets a number: `earliest_2`.

| Column | What it holds |
|---|---|
| `earliest`, `latest` | The first and the last day the date can mean, in ISO 8601 (see [below](#chronos-iso)) |
| `date_as_written` | Your source's own words |
| `date_in_full` | The date as a historian writes it, in the calendar the source used |
| `date_calendar` | That calendar: *Julian*, *Gregorian*, or both if it changed within the date |
| `date_status` | *verified*, *approximate*, *disputed* or *unverified*; or *to be chosen*, or *not read* |
| `date_readings` | How many readings the words have |
| `date_explanation`, `date_assumptions` | Why, and what was assumed |
| `date_problem` | Why there are no days, if there are none |
| `chronos_version` | Which version of the tables gave the answer |

(chronos-from-table)=
**From "Read my table".** You can also start there. Where a column is read as
the date, and some of it is not plain years, press **Work out the days** beside
that column. If every date has one reading, or none, the days are added at
once, and you stay where you are. If some have several, this Table page opens
with your column already read: choose what you can, and press **Use these
days**. Either way your choices for the other columns are kept, and the page
says how many dates have days, and which place they were read for. Years, such
as `1212` or `1212-1259`, and ISO dates are taken as they stand. A date that is
not settled, or cannot be read, keeps your source's words and has no days.

**On into PLATO.** The other tools take `earliest` and `latest` as the dates of
a place, so you can drop the saved file on the page and go on as with any
[table of your own](tables-of-places.md).

(chronos-iso)=
## How the days are written

Until 1582, and in England until 1752, sources used the **Julian calendar**
(Old Style). Computers use **ISO 8601**, which carries today's Gregorian
calendar back over all the centuries before it existed. The same day has a
different date in each: 23 August 1338 in the source is `1338-08-31` in ISO
8601.

- `earliest` and `latest`, and every date in PLATO's formats, follow ISO 8601,
  so that dates from different sources can be compared.
- **Do not quote an ISO date as the date of a document.** Quote the source's
  words, or `date_in_full`.
- **A whole year or month stays that year or month.** A deed dated only 1212 is
  written `1212`, and one of June 1215 is `1215-06`. The days they cover were
  those of the source's calendar, a week or so away from the same days in ISO
  8601.
- **A year of a reign is not a calendar year**, so it is written in days:
  12 Edward III is `1338-02-02` to `1339-02-01`.
- **ISO 8601 has a year 0.** 1 BC is `0000`, and 2 BC is `-0001`.

:::{admonition} If your table already holds ISO dates
:class: warning

Do not read them again here. A date in figures, such as `1338-08-23`, is taken
for a day of the calendar your source used, and would be moved by eight days.
The page tells you when it meets one from before 1583.
:::

## What it knows

England is covered best: regnal years from William I, double years of grace
(1688/9), some 200 feasts with their eves, morrows and octaves, law terms,
fairs, Kalends, Nones and Ides.

For **the rest of Europe** it knows when the calendar changed and when the year
began in some 47 states and cities. It knows the regnal years of the popes, of
the kings of Scots and of France, and of the German kings and emperors; and
those of some kings of Castile, Portugal, Sicily and Naples, Hungary and
Bohemia.

**Beyond Europe** it reads dates of Japan, China, Korea, Vietnam and India, and
the Hebrew, Islamic, Coptic, Ethiopian, Persian, Thai and French Republican
calendars.

## What it cannot do

- **Western years BC.** "44 BC" is refused. Chinese dates go back to 100 BC.
- **"c. 1250"** is refused, because it does not say how many years on either
  side are meant. Give the limits you would accept: `1240x1260`.
- **A century**, such as "13th century", is refused.
- **A day in figures alone that could be read in either order**, such as
  23/08/1338, is refused. Write the month as a word.
- **English rulers before 1066** have approximate reigns only.
- **Many kings are missing**: any of Poland, Denmark, Norway or Sweden, and
  several of Spain, Portugal, Sicily, Naples, Hungary and Bohemia. No good
  source was found for the day from which their years were counted.
- **China before 100 BC and Korea before 918**, and some eras of smaller states.
  For Vietnam after 1883 it gives the whole year, not the day.
- **Some eras of India**, among them those of Harsha, Lakshmaṇa Sena and Akbar.
- **An Islamic date may be a day or two out.** The tool follows a fixed rule.
  Where the month was begun by sight of the moon, the day could differ.
- **It does not know your source.** It cannot tell that a scribe wrote the
  wrong year, though it says so when a weekday and a date do not agree.

It has been tried in Chromium, at the size of a desk and of a phone, by
keyboard, and in light and dark. It has not been tried on a real phone, with a
screen reader, or in Safari.

## How far to trust it

**Each answer says how sure it is.**

| Mark | What it means |
|---|---|
| Checked | The facts used were checked against a source |
| Approximate | The exact day is not known, and the answer is the nearest that can be given |
| Disputed | Authorities do not agree about a fact used |
| Not yet checked | A fact used has still to be checked. Check it yourself before you rely on it |

**It was tested on real dates**, taken from printed editions in which the
editor gives the modern date, and for Japan and China from pages that give both.
A date counts as right if the day meant is among the readings.

| Dates from | Right |
|---|---|
| England | 100 of 100 |
| The rest of Europe | 40 of 40 |
| German kings and emperors | 40 of 42 |
| France | 57 of 58 |
| Castile, Portugal, Sicily, Naples, Byzantium | 41 of 53 |
| Hungary | 16 of 20 |
| Japan and China | 142 of 156 |

These figures flatter it. They were reached after the faults that the same
dates showed had been mended. At its first run it read 81 of the 100 English
dates. Expect it to miss some wordings in a kind of document it has not met.

## Tell us about a date

If it reads a date wrongly, or cannot read one that it should, please
[tell us](https://github.com/pelagios/plato-tools/issues/new?template=chronos-date.yml).
Give the words exactly, where they are found, and the day you think they mean.
This needs an account on GitHub, and what you write there is public.

## On the command line, and in your own program

`plato-tools dates` reads a column in the same way:

```
plato-tools dates --column date deeds.csv
```

It writes `deeds-dates.csv`. It never chooses for you: a date with several
readings is left without days, unless you give `--several all`, which covers
them all. With `--keep-plain`, years and ISO dates are taken as they stand, as
"Read my table" takes them. `plato-tools dates --read "12 Edward III"` reads one date.

The tables of rulers, feasts and calendars, each value with its source, and the
code in Python and JavaScript, are free to use:
[how to use them](https://github.com/pelagios/plato-tools/tree/main/chronos).

## Sources, credit and licence

**Sources**, at the top of the page, lists every work the tables rest on.

The tables, text and logo are under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and the code under the
BSD 3-Clause Licence. Please credit: Stephen Gadd, *Chronos: historical dates*
(2026), <https://plato.pelagios.org/tools/#chronos>. Some of the East Asian
tables are the work of others, whose
[notices](https://plato.pelagios.org/tools/chronos/notices.txt) must go with
them.
