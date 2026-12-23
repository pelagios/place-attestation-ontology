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

## Years before the common era

PLATO writes years as historians do. `-0500` is 500 BCE, `-0001` is 1 BCE, and
the year after it is `0001`: there is no year 0.

ISO 8601, the international standard for dates, counts differently. It has a
year 0, which is 1 BCE, so every earlier year is one less than the historian's:

| The year | In PLATO | In ISO 8601 |
|---|---|---|
| 500 BCE | `-0500` | `-0499` |
| 2 BCE | `-0002` | `-0001` |
| 1 BCE | `-0001` | `0000` |
| 1 CE | `0001` | `0001` |

This matters when dates pass between PLATO and something that follows ISO 8601:
Linked Places Format, and dates in RDF that carry a type (`xsd:gYear`,
`xsd:date`, `xsd:dateTime`). A date copied across unchanged is a year out. So
500 BCE in RDF is either the plain text `"-0500"`, which is PLATO's own, or
`"-0499"^^xsd:gYear`, whose type says that it follows the standard. PLATO tools
converts in both directions; a program of your own must do the same.

Two more rules. A year of `-100000` or earlier is a round figure ("575 million
years ago"), so it is never changed. And a date in the year 0 is a mistake in
PLATO data: PLATO tools' check warns of it, because it usually means that the
dates were written as ISO 8601 has them, and that every one before the common
era needs one more.

## Text

The properties that hold text a person writes (`toponym`, `notes`,
`source_label`, `authority_title` and the rest) take any literal, with a
language tag (`"Bristowe"@enm`) or without one: their range is `rdfs:Literal`,
not `xsd:string`, since in OWL 2 a language-tagged literal is not an
`xsd:string`, and a reasoner would otherwise find the data inconsistent.
`duration` is the same, though an `xsd:duration` such as `P42D` is what is
expected. The ontology is checked with a reasoner on every change, so that it
stays consistent for anyone who reasons over data in it.
