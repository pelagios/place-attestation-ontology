---
myst:
  html_meta:
    "description": >-
      Publish data about historical places as linked data with PLATO: addresses, RDF, dates in ISO 8601, and links to other gazetteers.
    "property=og:description": >-
      Publish data about historical places as linked data with PLATO: addresses, RDF, dates in ISO 8601, and links to other gazetteers.
---

# Linked data

PLATO is an OWL ontology. Everything in this guide, from the spreadsheets to
the JSON formats, is a way of producing RDF in it.

## Addresses

| What | Permanent address |
|---|---|
| The ontology | <https://w3id.org/plato> (namespace `https://w3id.org/plato#`) |
| Ontology reference documentation | <https://plato.pelagios.org/index-en.html> |
| JSON Schemas | `https://w3id.org/plato/schemas/plato.schema.json`, `…/place-centric.schema.json`, `…/attestation-centric.schema.json`, `…/candidate-set.schema.json` |
| JSON-LD context | <https://w3id.org/plato/schemas/plato.context.jsonld> |
| Spreadsheet table definitions (CSVW) | <https://w3id.org/plato/schemas/tables/csv-metadata.json> |

The ontology address answers with HTML in a browser and with RDF to a client
that asks for it. The files themselves are published at
`https://plato.pelagios.org/ontology.ttl`, and as
`.jsonld`, `.owl` (RDF/XML) and `.nt` (N-Triples). All four are the same
graph: the Turtle is the source file, and the others are generated from it
and checked against it on every release.

## Spreadsheets to RDF

The spreadsheet tables are described in the W3C standard
[CSV on the Web](https://www.w3.org/TR/tabular-data-primer/), so any CSVW
processor converts them. With the reference implementation,
[rdf-tabular](https://github.com/ruby-rdf/rdf-tabular):

```bash
# with csv-metadata.json in the same folder as the ten CSV files
rdf serialize --validate --input-format tabular --minimal --output-format turtle csv-metadata.json
```

Use `serialize --validate` to check a set of tables: rdf-tabular's plain
`validate` command reports broken references as warnings and still says the
input is valid.

Identifiers in the output are relative to the files (`places.csv#bristol`,
`names.csv#row-3`), because CSVW cannot build an address from a cell of
another table. They are for checking the tables, not the dataset's addresses,
which PLATO fixes: a place's is the base, then `place/`, then its
`place_id`; a source's is the base, then `source/`, then its `source_id`; and
the dataset's is its `dataset_uri`, or the base if that is empty. The base is
one given for the conversion, else the about sheet's `base_uri`, with a `/`
added unless it ends in `/` or `#`; every character of an identifier other
than the unreserved characters of RFC 3986 (`A-Z a-z 0-9 - . _ ~`) is
percent-encoded as UTF-8. The attestations have no address of their own
here; PLATO tools gives each one when you
[publish the dataset](tools.md#publishing-your-dataset). The dataset node is already named by `dataset_uri` in the output, when it is
given; when it is empty, a CSVW processor names it after the file,
`about.csv`, since a URI template has no fallback value. See
[converting](tools.md#converting) for how PLATO tools applies the rest.
Every node is typed, and every attestation has exactly one subject, source,
date and citation, so the output is complete PLATO without further
processing.

The about sheet's authors are an exception. CSV on the
Web can split the `creator` cell into authors but cannot take one apart, so
an author written with a name and an address, `Stephen Gadd
<https://orcid.org/0000-0003-3060-0181>`, becomes that text as the dataset's
`dcterms:creator`. PLATO tools makes the address a link, the
`dcterms:creator`, and gives it the name as its `foaf:name`, as a JSON
document's `creator` does.

## Without installing anything

[PLATO tools](https://plato.pelagios.org/tools/) converts between PLATO JSON, RDF (it reads N-Triples,
N-Quads and Turtle, and writes N-Triples), the spreadsheet tables and Linked
Places Format, in the browser, and checks RDF against the terms the ontology
declares. The same conversions run [from the command line](https://github.com/pelagios/plato-tools#from-the-command-line) for batch
work, with Node.js 24 or later: for example,
`npx github:pelagios/plato-tools convert --to ntriples data.jsonl`. Large RDF
files are handled through a working database on disk, as in the browser, so
memory stays roughly constant at any size.

## Citing a place in a gazetteer that changes

A place's evidence grows and is corrected while its identity stays the
same, so a citation of it has to say which state was meant. PLATO gives
three pieces for that.

- **A version.** A gazetteer carries a version (`version` in JSON,
  `dcat:version` in RDF). Cite a place as its address plus the gazetteer
  version, as PeriodO is cited. A frozen snapshot published under its own
  address points back with `isVersionOf` and `previousVersion`.
- **Nothing is deleted once published.** When a gazetteer's `status` is
  `published`, its attestations are append-only. A correction is a new
  attestation that supersedes or contradicts the old one, and a withdrawal
  is one that retracts it (`plato:Retracts`). A retraction is made by the
  gazetteer that published the attestation, with the maintainer who signs
  for it as its contributor; a maintainer who disputes another gazetteer's
  attestation contradicts it (`plato:Contradicts`) rather than retracting
  it. Every attestation carries its
  `created` time, so the state as of any date can be worked out from the
  data itself. Before publishing a new version, check that it keeps this
  rule: [PLATO tools](https://plato.pelagios.org/tools/) compares it with the
  earlier one and lists anything deleted or changed (see
  [comparing two versions](tools.md#comparing-two-versions)). From the
  command line: `npx github:pelagios/plato-tools compare earlier.jsonl later.jsonl`.
- **Addresses for attestations.** An attestation can only be withdrawn or
  replaced by pointing to it, so every attestation in a published dataset
  should have a permanent address of its own (`@id`). This is a
  recommendation for now, and is meant to become a requirement. PLATO tools
  gives every attestation one, the same each time the same data is
  published, and keeps those of the previous release: see
  [publishing your dataset](tools.md#publishing-your-dataset).
- **A state on request.** A platform can offer that state directly through
  datetime negotiation on the place's address ([RFC 7089, "Memento"](https://www.rfc-editor.org/rfc/rfc7089)):
  ask for the address as it stood at a moment, and get the attestations that
  held then. PLATO recommends this to platforms but does not require it.

## JSON to RDF

Add the JSON-LD context to a JSON document, as described under
[JSON formats](json.md), and expand or convert it with any JSON-LD 1.1
processor.

## Numbers

Seven properties take a number: `certainty`, `fuzziness` and
`identity_certainty` (each from 0 to 1), `relative_bearing` (degrees, from 0
to 360), `relative_distance` (metres) and `precision_km` (kilometres), both
zero or more, and a match candidate's `similarity_score`. The ontology does
not tie them to one kind of number, because each format writes numbers its
own way: JSON-LD writes a whole number as `xsd:integer` and any other as
`xsd:double`, a CSV on the Web processor writes the spreadsheets' numbers as
`xsd:decimal`, and Turtle written by hand may use any of these or
`xsd:float`. All are accepted, and a tool reading PLATO should compare the
values, not their types: `1`, `1.0` and `1.0E0` are the same certainty.
PLATO tools writes a whole number as `xsd:integer` and any other as
`xsd:double`, as JSON-LD does.

## Dates

PLATO writes dates as the international standard for dates, ISO 8601, has
them, and follows it strictly. A date is a year (`1212`), a month (`1215-06`)
or a day (`1215-06-22`). The standard settles two things that a date does not
show on its face.

### Years before the common era

The standard has a year 0. It is the year historians call 1 BCE. So every year
before the common era is one less than the historian's number:

| The year | Written |
|---|---|
| 500 BCE | `-0499` |
| 2 BCE | `-0001` |
| 1 BCE | `0000` |
| 1 CE | `0001` |

To write a year BCE, take one from its number and put a minus sign in front.
500 BCE is `-0499`. This is awkward for a reader, but it makes sums work: from
`-0001` to `0001` is two years, as it should be.

### Days before 1582

A day is in the Gregorian calendar, the one in use now. That holds even for
days before the Gregorian calendar began in 1582, and for countries that kept
the older Julian calendar long after (England until 1752, Russia until 1918).
The Gregorian calendar is simply counted backwards. Its name for this is the
*proleptic* Gregorian calendar.

So a day that your source gives in the Julian calendar must be converted. The
difference grows over time:

| The source's day (Julian) | Written |
|---|---|
| 14 October 1066 | `1066-10-20` |
| 15 June 1215 | `1215-06-22` |
| 29 May 1453 | `1453-06-07` |
| 30 January 1649 | `1649-02-09` |

One rule covers every source, so days from Rome, London and Moscow can be put
in one order. Where a source begins its year on 25 March, as English sources
did until 1752, give the year that began on 1 January: the execution of
Charles I, 30 January 1648 to those who saw it, is in 1649.

### Keep the source's own words

Always put the date as the source writes it in `sourceLabel` (the `date`
column of the spreadsheets): "the 15th of June", "500 BC", "29 May 1453".
This matters more than it seems. The stored day cannot be turned back into
the source's day unless you know which calendar the source used, and nothing
in the date says. The source's words are the date to quote. The stored date
is for sorting and comparing.

### A year or a month alone

If you know only the year or the month, write only that: `1212` or `1215-06`.
Do not turn it into a first and last day. No calendar conversion applies to a
year or a month alone, and a run of days would claim more than the source
says.

### In linked data

Linked Places Format, EDTF, and dates in RDF that carry a type (`xsd:gYear`,
`xsd:date`, `xsd:dateTime`) all count as ISO 8601 does. So a PLATO date
passes to and from them unchanged: 500 BCE is the plain text `"-0499"` or
`"-0499"^^xsd:gYear`. A program of your own need not convert anything.

### Data written before this rule

Up to version 0.9.0-alpha.3, PLATO's JSON Schema gave `-0500` as 500 BCE, as a
historian might write it. PLATO did not say which calendar a day was in. If
you have data written before 0.9.0-beta.1:

- find out how its years before the common era were written. If `-0500` was
  meant as 500 BCE, add one to each such year (`-0500` becomes `-0499`, and
  `-0001` becomes `0000`). If the years already count as ISO 8601 does, as
  they should where they came from Linked Places Format, EDTF or typed RDF,
  leave them alone;
- convert each Julian day to its Gregorian day, and keep the source's wording
  in `sourceLabel`. If the source began its year on 25 March, check that the
  year is the one that began on 1 January;
- do the same wherever a date is held: the bounds of a timespan, an
  `edtfString`, the period a dataset covers, and the dates of its sources.

Nothing in a file says how it was written, so no program can do this for you
safely. Years of the common era, and dates given only to the year or month,
need no change.

## Text

The properties that hold text a person writes (`toponym`, `notes`,
`source_label`, `authority_title` and the rest) take any literal, with a
language tag (`"Bristowe"@enm`) or without one: their range is `rdfs:Literal`,
not `xsd:string`, since in OWL 2 a language-tagged literal is not an
`xsd:string`, and a reasoner would otherwise find the data inconsistent.
`duration` is the same, though an `xsd:duration` such as `P42D` is what is
expected. The ontology is checked with a reasoner on every change, so that it
stays consistent for anyone who reasons over data in it.
