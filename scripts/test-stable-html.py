# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib==7.1.4"]
# ///
"""Check stable HTML fragment targets independently of the namespace publisher."""

import unittest
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

from rdflib import Graph, RDF, RDFS, URIRef

ROOT = Path(__file__).resolve().parents[1]
LEGACY = "https://scbrown.github.io/quechua/ns#"
STABLE = "https://w3id.org/intigraph/quechua/ns#"


def declarations(filename, namespace):
    graph = Graph().parse(ROOT / filename, format="turtle")
    # Deprecated classes and properties still need working fragment targets.
    return {
        str(term).removeprefix(namespace): str(term)
        for kind in (RDFS.Class, RDF.Property)
        for term in graph.subjects(RDF.type, kind)
        if isinstance(term, URIRef) and str(term).startswith(namespace)
    }


class TermTable(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = Counter()
        self.rows = []
        self.cells = []
        self.cell = None

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids[attributes["id"]] += 1
        if tag == "tr":
            self.fragment = attributes.get("id")
            self.cells = []
        elif tag == "td":
            self.cell = []
            self.cells.append(self.cell)
        elif tag == "a" and self.cell is not None:
            self.cell.append(attributes.get("href"))

    def handle_endtag(self, tag):
        if tag == "td":
            self.cell = None
        elif tag == "tr" and self.cells:
            self.rows.append((self.fragment, self.cells))


def check_html(html, stable, legacy):
    table = TermTable()
    table.feed(html)
    table.close()
    for fragment, count in table.ids.items():
        if count > 1:
            raise ValueError(f"duplicate anchor: {fragment}")
    for fragment, cells in table.rows:
        if not fragment or fragment not in stable:
            raise ValueError(f"missing or unknown row id: {fragment}")
        expected = [[stable[fragment]], [], [legacy[fragment]]]
        if cells != expected:
            raise ValueError(f"wrong links for {fragment}: {cells}, expected {expected}")
    missing = stable.keys() - {fragment for fragment, _ in table.rows}
    if missing:
        raise ValueError(f"missing anchors: {sorted(missing)}")


class StableHTMLTests(unittest.TestCase):
    def test_catalog(self):
        stable = declarations("ns-stable.ttl", STABLE)
        legacy = declarations("ns.ttl", LEGACY)
        self.assertTrue(legacy)
        self.assertEqual(stable.keys(), legacy.keys())
        check_html((ROOT / "ns-stable.html").read_text(encoding="utf-8"), stable, legacy)

    def test_mutations(self):
        stable = {name: STABLE + name for name in ("A", "B")}
        legacy = {name: LEGACY + name for name in ("A", "B")}
        html = f"""<table>
        <tr id="A"><td><a href="{STABLE}A">A</a></td><td>Class (deprecated)</td>
        <td><a href="{LEGACY}A">Legacy IRI</a></td></tr>
        <tr id="B"><td><a href="{STABLE}B">B</a></td><td>Property</td>
        <td><a href="{LEGACY}B">Legacy IRI</a></td></tr>
        </table>"""
        check_html(html, stable, legacy)
        swapped = html.replace(legacy["A"], "PLACEHOLDER").replace(
            legacy["B"], legacy["A"]
        ).replace("PLACEHOLDER", legacy["B"])
        for name, mutant, error in (
            ("missing id", html.replace('id="A"', ""), "missing or unknown row id"),
            ("missing row", "<table>" + html.split("</tr>", 1)[1], "missing anchors"),
            ("duplicate id", html.replace('id="B"', 'id="A"'), "duplicate anchor"),
            ("wrong stable", html.replace(stable["A"], stable["B"]), "wrong links"),
            ("swapped legacy", swapped, "wrong links"),
        ):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, error):
                check_html(mutant, stable, legacy)


if __name__ == "__main__":
    unittest.main()
