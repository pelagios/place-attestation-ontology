---
myst:
  html_meta:
    "description": >-
      A worked example: from the place names in a text to an index of places linked to Pleiades, and to a file in Linked Places Format.
    "property=og:description": >-
      A worked example: from the place names in a text to an index of places linked to Pleiades, and to a file in Linked Places Format.
---

# An index of places in a text, linked to Pleiades

Many editions and studies keep an index of the places a text mentions: for each
place, the forms of its name as the text spells them, perhaps its name in
another language, and the passages where it is found. This page follows one
such index from a table to a dataset in PLATO's shape, with each place linked to
its record in [Pleiades](https://pleiades.stoa.org/), the gazetteer of ancient
places, and then to Linked Places Format, which other Pelagios tools read.

The example is a small one: the 27 places of an index to Vitruvius' *De
architectura*, each with the Latin forms found in the text, the passages
(book, chapter and section) where each form is found, and the place's
conventional Greek name. Nothing in it is special to Vitruvius or to Latin. The
same steps serve any list of places and the passages that name them.

## What you end with

- every place has one web address of its own, under an address you choose;
- every passage that names it is one statement about it, giving the form of the
  name as the text spells it, its language, and the passage;
- a name that is *not* read in the text, such as a conventional Greek name, is
  kept apart from those, and says what it is;
- each place you have decided is a place in Pleiades is linked to it, and a
  place you have not decided about is not;
- the dataset can be written out as Linked Places Format.

## 1. Make a table

[PLATO tools](https://plato.pelagios.org/tools/) reads a table of places as a
CSV file, a sheet of a workbook, or GeoJSON (see [your own table of
places](tables-of-places.md)). It does not read an index kept in another shape
of JSON, or in HTML: given one, it says that it is not a PLATO document, and
stops. If your index is in such a file, write its rows out as a CSV file first.
A few lines of any scripting language will do, or a spreadsheet program, by
hand, if the index is short. Nothing is lost by doing so: the table is only the
way in.

**Make one row for each statement**, not for each place. The first rows of the
table for Athens in the example are

```text
id,name,language,source,locator
Athenae,Athenis,la,"Vitruvius, De architectura (ed. Diego Kurilo, V514)",1.6.4
Athenae,Atheniensis,la,"Vitruvius, De architectura (ed. Diego Kurilo, V514)",2.1.5
Athenae,Atheniensium,la,"Vitruvius, De architectura (ed. Diego Kurilo, V514)",6.praef.3
Athenae,Athenienses,la,"Vitruvius, De architectura (ed. Diego Kurilo, V514)",6.praef.3
Athenae,Ἀθῆναι,grc,"Conventional historical Greek name, not a reading of V514 (Perseus catalog and ancient-name lexica)",
```

with one row for every form that a passage has. The columns, and why each is as
it is:

**id**
: One id for the place, the same on every row about it. It becomes the place's
  web address, under the [base address](tables-of-places.md#place-ids-and-the-base-address)
  you choose. Because the rows of a place give *different* names (a Latin form
  in one passage, another in the next, a Greek name), PLATO tools cannot pick
  one of them as the place's label, and **uses the id as the label**. The label
  is also what is first sent to a gazetteer when the place is looked up. So
  choose as the id the name you would want as the place's heading, here the Latin
  name `Athenae`, and not a code or a name in another language (an id of `athens`
  would be looked up as a Latin word). Keep to letters, digits and `- . _ ~`.

**name**
: The name as the passage spells it. If a passage spells the same place in
  several ways, give each form its own row, as `Atheniensium` and `Athenienses`
  are above.

**language**
: The language of that row's name, as a language code: `la` for Latin, `grc` for
  ancient Greek. Give it on every row. It belongs to the **name** only: another
  name in an *Alternative names* column is given no language, since other names
  are so often in other languages (a row named Roma may list Rome and Urbs). To
  give one a language, write it after an `@` (`Athenienses@la`), or give it a
  row of its own, as here.

**source**
: The work the statement comes from. Use the same wording on every row, so that
  the rows are about one source.

**locator**
: Where in that source the statement is found: a page, a folio, a passage such
  as `1.6.4`. PLATO tools guesses a column headed `locator`, `locus`, `passage`
  or `folio` (change it in the columns table if yours has another heading). It
  is the citation's *locator*, so the work is one source and each passage is a
  place in it. Leave it empty where there is none, as for the Greek name below.
  Linked Places Format has no slot for a locator of its own: it is written in
  the citation's label, after the source's title (*Vitruvius, De architectura
  (ed. Diego Kurilo, V514), 1.6.4*).

**A name that is not read in the text** has a row of its own, with its own
language and a source that says what it is, as the Greek row above does. It is
then a statement about the place, with that source, and is never mistaken for a
form the text attests.

Anything else you know (how many times the text names the place, a note on its
identification) can go in a further column. A column PLATO tools does not
recognise is kept as a note. **A note is kept in PLATO JSON but is not written
to Linked Places Format**, which has no place for it, so anything that must
reach that format belongs in a name or a source.

## 2. Follow Map your data

The tools' guided workflow, {ref}`Map your data <methodos-map-your-data>`, takes a
table of places from its columns to a map in eleven steps, and is the way to do
this on the page: it runs the steps that need nothing from you, hands each
step's file to the next, and keeps your place if you leave and come back. Press
**Start with a spreadsheet** at the top of the page, and choose your CSV file.
You need an account of your own with the World Historical Gazetteer (WHG) and a
WHG token for step 4 (see {ref}`the WHG token <the-whg-token>`). The page asks
at that step whether it may reach WHG, and nothing is sent before it. (The
pictures on this page were taken before the workflow's wording was revised, so
some buttons in them have other names.)

**Steps 1 to 3: the table, checked and converted.** The page shows each column,
a few examples of it, and what it will be read as. Check it before you go on:

```{image} _static/places-in-a-text-columns.jpg
:alt: Step 1 of Map your data, with the workflow's steps listed beside it. The table "Which column holds what" for the table of the example. Each column has three examples and a choice of what it is read as: id as Place id, name as Name, language as Language of the name, source as Source, locator as Where in the source. Below it, the reading option "Rows with the same id are one place" is ticked.
```

Open **More about reading the table** and tick **Rows with the same id are one
place**: several rows have the same id, and
without the option that is a problem. The check then says *No problems found.
Read 197 rows, 27 places, 197 attestations*, and warns, once, that the rows of 26
places give different names, so that the label of each is its id. That is the
warning described above, and it is what was meant. Step 3 converts the table to
PLATO JSON, which keeps everything the table says.

**Step 4: look the places up, in Pleiades only, and in Latin.** Before you send
anything, the page says what would be sent. Two settings make the difference for
a list of ancient places:

- **Look only in Pleiades.** WHG holds many gazetteers, and a place such as
  Athens has records in a dozen of them. It answers a search with its best ten
  records by default, and the records of the other gazetteers can crowd
  Pleiades' out. In the example, looking in every source found a Pleiades record
  for 14 of the 27 places among the first ten; looking only in Pleiades found
  one for all 27, by the Latin name alone. Press **Narrow the search**, and
  under **Only these sources** tick Pleiades. The list of steps then says what
  the search is narrowed to, and the searches exactly as sent, under **More ways
  to look up (for experts)**, have `"namespaces":["pl"]`.
- **Give the language of the names.** Each name is sent with its language where
  it has one. A place's label here is its id, which has none, so **Details** may
  say that most of the names "are sent without a language". Under **More ways to
  look up (for experts)**, give the language as `la` (type "latin" and choose it
  from the list), and **Details** then says that names with no language of
  their own are sent as `la`.

Then press **Look up 27 places in WHG**. Each place's label is sent, with its
language and how you narrowed the search, and nothing else unless you have asked.
The lookup uses under 1% of what WHG allows each token in a day.

**Step 5: decide which matches are right.** What comes back is a list of
suggestions, and **a suggestion is a claim by no one until you decide**. For each
place the review shows each Pleiades record with its number, its names, its kind
of place, its licence and, where Pleiades gives it, its position:

```{image} _static/places-in-a-text-review.jpg
:alt: Step 5 of Map your data, with the workflow's steps listed beside it. The match review for the place Alexandria, at 21 of 27 places reviewed. The first Pleiades record is shown with its names, its kinds of place, WHG's score, its licence (CC-BY-3.0) and its address, under four buttons: Same place, Not this one, Different places and Flag.
```

Some things to look for:

- WHG's score says how a record compares with the best answer to *that* search,
  not how likely it is to be right: the best answer scores 100 whatever it is,
  and several records can score 100 together (for Egypt, the Roman province
  and the ancient region both did).
- A place with several good candidates, such as Alexandria, is left to you. The
  page says how many places these are and never accepts them in bulk.
- A Pleiades record may have no position (the review says that WHG has no
  location for it, so it is not on the map). The others are shown by number on
  a small map above the list.
- **An index made by matching forms can hold words that are not the place.** A
  form that is also an ordinary word, or an adjective, or another place, is
  looked up as the place it was indexed under. Reading the candidates is a good
  time to check your index too.
- **The button that accepts the clear matches together is a convenience, not a
  judgement.** A match is clear when it is WHG's top answer, with the name
  searched for or a score of 90 or more, and nothing else fits as well (see
  {ref}`Map your data <methodos-map-your-data>`, step 5). That does not make it
  the right record. Those accepted are listed, each with its own **Undo**: read
  them, as you would any others.

Choose **Same place** for the record you accept, and the matches you accept for a
place are written together as one statement, with you as its author. The page
asks for your name at the first decision.

**Steps 6 and 7: save the decisions, and take the locations.** Press **Save my** *n*
**matches and go on**, and your decisions are added to the places. *Use the
locations of the matches* then adds, for each matched place, the one point WHG
gives for the record, as a located statement that cites the gazetteer and carries
its licence. The places that cannot take one are named, with why. Nothing is taken
until you press the button, and **Undo** takes it out again. A record with no
position gives none.

**Steps 8 and 9: check the result and compare it.** Both run by themselves. The check reads the dataset
again (in the example, 27 places and 239 attestations: the 197 of the table, and
a match and a location for each of 21 places), and the comparison shows that
nothing you began with was deleted or changed.

**Step 10: see the places on the map.** This is where the map is. It shows each
place that now has a location, and its card gives its names, its sources and
the statements about it:

```{image} _static/places-in-a-text-map.jpg
:alt: Step 10 of Map your data: the map of the places in Chora, with the workflow's steps listed beside it. The 27 places are listed, 21 with a location, and the points lie around the Mediterranean, in Mesopotamia, in the Congo region and in the Indian Ocean.
```

The map of the whole dataset comes *after* the matches are decided, so it is a
way to see whether they are sensible. **A point is a poor
location for a place that is not a point.** A river, a province or an island has
a representative point in Pleiades, and WHG gives that one point: the River Nile
here is a point near Lake Kivu. Look at the places that sit where you would not
expect them and go back a step if you want to change a decision.

**To look a place up again from the map**, open a place's card in the map (find
it by name in the list of places) and press **Find in a gazetteer…**. The panel says what it will send (the name and its
language, and where it looks) before it sends anything. It then draws each
candidate as a numbered marker on the map, listed in order of distance from the
place's own location, and nothing is chosen for you: a marker is a suggestion
until you adopt it. What you narrowed the search to, Pleiades in this example,
applies here too.

```{image} _static/places-in-a-text-candidates.jpg
:alt: The map in step 10 after looking Alexandria up from its card. Ten numbered markers, the candidates, lie between Egypt and Afghanistan. The card on the left lists candidate 1, a Pleiades record in Afghanistan, with the label "same spelling".
```

For Alexandria, which has no location of its own, the ten Pleiades candidates
are spread from Egypt to Afghanistan, and the first of them, the one that matches
the spelling exactly, is in Afghanistan. A list of names and scores does not show
that; the map does. This is also why the page never accepts such a place in bulk.

**Step 11: download the results.** The format chosen first is a spreadsheet that
summarises your decisions; choose the one you want in the list, and press
**Download**. PLATO JSON keeps everything, and Linked Places Format is the one that other
Pelagios tools read.

## 3. The addresses, and Linked Places Format

PLATO tools records every match found in WHG as WHG's own address for the
record, `https://w3id.org/whg/id/place:` and the gazetteer's short code, here
`pl` for Pleiades, and the record's number. That address opens WHG's page for the
Pleiades record. Pleiades' own address for it has the same number,
`https://pleiades.stoa.org/places/423025`, and that is the one readers of a
Pleiades-linked file will expect. When you write Linked Places Format, tick
**Link matches at their own gazetteer's address** under Options (on the command
line, `convert --to lpf --authority-links`), and each match with a Pleiades,
Wikidata, GeoNames or Getty TGN record is written at that gazetteer's address,
with the report naming each:

```text
"links": [{ "type": "exactMatch", "identifier": "https://pleiades.stoa.org/places/423025" }]
```

PLATO JSON keeps WHG's address either way, with the number, so nothing is lost by
choosing.

**What Linked Places Format keeps, and what it leaves out.** Its places keep
their names with their languages, the source and passage each name is cited
from, the links you decided on, and a position for each place that has one. It
leaves out the notes, the place's own id, who made each decision and when. The
converter's report names each of these, with how many there were. PLATO JSON
keeps all of them.

## 4. On the command line

The same steps are commands, for a long list or a script (the commands are in
the [PLATO tools README](https://github.com/pelagios/plato-tools#from-the-command-line)).
The decisions are made on the page, in the review; the command line makes and
applies the work file.

```text
plato-tools check --same-id --base https://example.org/vitruvius/ places.csv
plato-tools convert --same-id --base https://example.org/vitruvius/ --to plato-json places.csv
plato-tools lookup --lang la --sources pl --reviewer "Your name" places.json
plato-tools apply --base https://example.org/vitruvius/ --review places.krisis.json places.json
plato-tools convert --to lpf --authority-links places.krisis-dataset.json
```

`--sources pl` is the Scope's *Only these sources* (WHG's short codes: `wd` is
Wikidata, `gn` GeoNames, `tgn` the Getty TGN); a code WHG does not have is
refused. `--dry-run` shows the queries as they would be sent. Asking for more
suggestions instead (`--limit 50`) found a Pleiades record for 26 of the 27 in
the example, among over four thousand suggestions to read. A work file made on
the command line can be opened in the page: choose the dataset, press **Resume a
review…**, and choose the work file. Reviewing needs no account; looking up does.

## What this does not do

- It does not decide for you which Pleiades record is the place. That is
  the review.
- It does not make a point a good location for a river, a province or a
  region.
- It does not publish. [Publishing your dataset](tools.md#publishing-your-dataset)
  gives each statement a permanent address and writes the files to deposit.
