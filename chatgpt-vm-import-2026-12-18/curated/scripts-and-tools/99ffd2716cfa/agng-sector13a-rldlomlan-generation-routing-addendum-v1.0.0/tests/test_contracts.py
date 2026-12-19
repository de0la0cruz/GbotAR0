from __future__ import annotations

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROUTING = json.loads((ROOT / "config/routing-map.v1.0.json").read_text(encoding="utf-8"))
SCHEMA = json.loads(
    (ROOT / "schemas/generated-artifact-envelope.schema.json").read_text(encoding="utf-8")
)
PROMPT = (ROOT / "prompts/OWNER_PARALLEL_ADOPTION_PROMPT.md").read_text(encoding="utf-8")
ADDENDUM = (ROOT / "docs/NORMATIVE_ADDENDUM.md").read_text(encoding="utf-8")


class Sector13ARoutingContracts(unittest.TestCase):
    def test_01_exact_case_sensitive_root(self) -> None:
        root = ROUTING["rootBinding"]
        self.assertEqual(root["canonicalRelativeRoot"], "GENERATIONS/RLDLOMLAN")
        self.assertTrue(root["exactCaseRequired"])
        self.assertFalse(root["tokenExpansionAllowed"])

    def test_02_supersedes_route_only_without_dual_write(self) -> None:
        supersession = ROUTING["supersession"]
        self.assertEqual(supersession["scope"], "GENERATION_OUTPUT_ROUTE_ONLY")
        self.assertFalse(supersession["newDualWriteAllowed"])
        self.assertEqual(
            supersession["priorArtifacts"], "LEAVE_BYTE_UNTOUCHED_AT_ORIGINAL_PATHS"
        )

    def test_03_base_archive_is_digest_pinned_and_immutable(self) -> None:
        base = ROUTING["baseline"]
        self.assertEqual(
            base["archiveSha256"],
            "fb6f1d1def3670caab5e7e84d7da213ab51ab10e620bb0be8d590be7dca579e6",
        )
        self.assertFalse(base["packageMutationAllowed"])

    def test_04_exact_ten_component_contracts(self) -> None:
        contracts = ROUTING["contracts"]
        self.assertEqual([item["id"] for item in contracts], list(range(1, 11)))
        self.assertEqual(len({item["producer"] for item in contracts}), 10)
        self.assertEqual(len({item["folder"] for item in contracts}), 10)

    def test_05_component_folders_are_ordered(self) -> None:
        for contract in ROUTING["contracts"]:
            self.assertRegex(contract["folder"], rf"^{contract['id']:02d}-[a-z0-9-]+$")

    def test_06_all_lifecycle_states_are_retained(self) -> None:
        self.assertEqual(
            ROUTING["artifactSemantics"]["lifecycle"],
            ["IN_PROCESS", "INTERMEDIATE", "PARTIAL", "FAILED", "RESUMED", "FINAL"],
        )
        self.assertEqual(
            ROUTING["artifactSemantics"]["completionRule"],
            "NO_HANDOFF_OR_CLOSURE_BEFORE_IMMUTABLE_RLDLOMLAN_EXPORT",
        )

    def test_07_runtime_substrate_is_separate_but_mutations_export(self) -> None:
        semantics = ROUTING["artifactSemantics"]
        excluded = semantics["runtimeSubstrateExcludedFromArtifactCopy"]
        self.assertIn("NEO4J_DATABASE_PAGE_AND_LOG_FILES", excluded)
        self.assertIn("DELTA_LIVE_TABLE_AND_TRANSACTION_LOG_FILES", excluded)
        self.assertIn("SECRETS_AND_CREDENTIALS", excluded)
        self.assertTrue(semantics["meaningfulRuntimeMutationRequiresExport"])

    def test_08_linkml_pydantic_are_strict(self) -> None:
        contract = ROUTING["contracts"][1]
        self.assertFalse(contract["extraFieldsAllowed"])
        self.assertFalse(contract["coerciveSchemaDriftAllowed"])
        self.assertFalse(SCHEMA["additionalProperties"])

    def test_09_llamaindex_and_ollama_safety(self) -> None:
        self.assertFalse(ROUTING["contracts"][3]["llmPathExtractionEnabled"])
        self.assertEqual(ROUTING["contracts"][4]["networkBinding"], "LOOPBACK_ONLY")

    def test_10_mlx_has_no_write_authority(self) -> None:
        self.assertFalse(ROUTING["contracts"][5]["writeAuthority"])

    def test_11_g0_is_single_durable_writer(self) -> None:
        authority = ROUTING["authority"]
        self.assertEqual(authority["singleDurableWriter"], "MINI/G0")
        self.assertTrue(authority["requiresAenEpochFenceAndWriterLease"])
        self.assertTrue(authority["writeForwardPreserved"])

    def test_12_source_and_chain_boundaries_hold(self) -> None:
        safety = ROUTING["sourceSafety"]
        self.assertTrue(all(safety[key] for key in (
            "sourceImmutable",
            "canonImmutable",
            "regularExpressionRegistryImmutable",
            "regularExchangeImmutable",
            "closedWavesImmutable",
            "priorCandidatesImmutable",
        )))
        self.assertFalse(safety["autoPromotionAllowed"])
        self.assertTrue(all(value is False for key, value in ROUTING["publicChain"].items() if key.endswith("Allowed")))

    def test_13_schema_binds_component_and_auxiliary_routes(self) -> None:
        pattern = SCHEMA["properties"]["relativePath"]["pattern"]
        for contract in ROUTING["contracts"]:
            self.assertIn(contract["folder"], pattern)
        for route in ROUTING["controlRoutes"]:
            self.assertIn(route["folder"], pattern)
        self.assertEqual(SCHEMA["properties"]["componentContractId"]["minimum"], 0)
        self.assertEqual(len(SCHEMA["allOf"]), 11)
        self.assertTrue(re.match(r"^sha256:", "sha256:" + "a" * 64))
        self.assertEqual(SCHEMA["$defs"]["sha256"]["pattern"], "^sha256:[0-9a-f]{64}$")

    def test_14_prompt_contains_all_routes_and_safety_tokens(self) -> None:
        self.assertIn("GENERATIONS/RLDLOMLAN/<wave-set-id>/<run-id>/", PROMPT)
        for contract in ROUTING["contracts"]:
            self.assertIn(contract["folder"], PROMPT)
        self.assertIn("SECTOR13A_RLDLOMLAN_ROUTING_NOT_LIVE", PROMPT)
        self.assertIn("LIVE_SECTOR13A_RLDLOMLAN_ROUTING", PROMPT)

    def test_15_normative_addendum_is_narrow_and_prospective(self) -> None:
        self.assertIn("changes one rule only", ADDENDUM)
        self.assertIn("No dual-write is allowed after cutover", ADDENDUM)
        self.assertIn("Adoption is prospective", ADDENDUM)
        self.assertIn("PROPOSED_NOT_CANONICAL_NOT_APPROVED", ADDENDUM)

    def test_16_closure_includes_leakage_and_registration(self) -> None:
        gates = ROUTING["closureGates"]
        self.assertIn("NO_NEW_GENERATION_ARTIFACT_LEAKAGE_OUTSIDE_RLDLOMLAN", gates)
        self.assertIn("G0_TERMINAL_MANIFEST_REGISTRATION", gates)
        self.assertEqual(ROUTING["successToken"], "LIVE_SECTOR13A_RLDLOMLAN_ROUTING")


if __name__ == "__main__":
    unittest.main()
