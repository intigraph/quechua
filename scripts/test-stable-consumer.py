# /// script
# requires-python = ">=3.12"
# dependencies = ["rdflib==7.1.4"]
# ///
"""Check published identity links from a consumer's fixed vocabulary."""

import unittest
from pathlib import Path

from rdflib import Graph, Namespace, OWL, RDF, RDFS

ROOT = Path(__file__).resolve().parents[1]
LEGACY = Namespace("https://scbrown.github.io/quechua/ns#")
STABLE = Namespace("https://w3id.org/intigraph/quechua/ns#")
GASTOWN = Namespace("http://aegis.gastown.local/ontology/")
TERMS = {
    "Directive": RDFS.Class,
    "Person": RDFS.Class,
    "appliesTo": RDF.Property,
    "issuedBy": RDF.Property,
    "contentHash": RDF.Property,
    "sourceKind": RDF.Property,
    "reviewAfter": RDF.Property,
}


class StableConsumerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.legacy = Graph().parse(ROOT / "ns.ttl")
        cls.stable = Graph().parse(ROOT / "ns-stable.ttl")

    def assert_alias(self, graph, name):
        targets = set(graph.objects(LEGACY[name], OWL.sameAs))
        self.assertEqual(targets, {STABLE[name]}, f"unexpected aliases for {name}")

    def test_catalog_terms(self):
        for name, kind in TERMS.items():
            with self.subTest(term=name):
                self.assert_alias(self.stable, name)
                self.assertEqual(set(self.legacy.objects(LEGACY[name], RDF.type)), {kind})
                self.assertEqual(set(self.stable.objects(STABLE[name], RDF.type)), {kind})

    def test_gastown_terms_are_distinct(self):
        for name in TERMS:
            with self.subTest(term=name):
                for graph in (self.legacy, self.stable):
                    self.assertNotIn((GASTOWN[name], OWL.sameAs, None), graph)
                    self.assertNotIn((None, OWL.sameAs, GASTOWN[name]), graph)

    def test_rejects_ambiguous_alias(self):
        graph = Graph() + self.stable
        graph.add((LEGACY.Directive, OWL.sameAs, STABLE.Person))
        with self.assertRaisesRegex(AssertionError, "unexpected aliases for Directive"):
            self.assert_alias(graph, "Directive")

    def test_rejects_missing_alias(self):
        graph = Graph() + self.stable
        graph.remove((LEGACY.issuedBy, OWL.sameAs, STABLE.issuedBy))
        with self.assertRaisesRegex(AssertionError, "unexpected aliases for issuedBy"):
            self.assert_alias(graph, "issuedBy")


if __name__ == "__main__":
    unittest.main()
