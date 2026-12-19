"""Neo4j constitutional admitted-graph-state gateway."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .contracts import canonical_digest, validate_edge


class GraphStoreError(RuntimeError):
    pass


NODE_LABELS = {
    "REGISTRY_ENTRY": "RegistryEntry",
    "EXCHANGE_ENTRY": "ExchangeEntry",
    "SOURCE_REVISION": "SourceRevision",
    "CHUNK": "Chunk",
    "AST_NODE": "AstNode",
    "SSE_OBSERVATION": "SseObservation",
    "RASE_SPARK_CAPSULE": "RaseSparkCapsule",
    "WAVE_ARTIFACT": "WaveArtifact",
    "CLAIM": "Claim",
    "CATALYTIC_CANDIDATE": "CatalyticCandidate",
}

RELATION_TYPES = {
    "REGISTRY_PROJECTS_TO_EXCHANGE",
    "OCCURS_IN",
    "CHUNK_OF",
    "AST_PARENT_OF",
    "STRUCTURES",
    "EXPLICIT_RELATION",
    "SEMANTIC_NEIGHBOR",
    "CITES",
    "DERIVED_FROM",
    "SYNTHESIZES",
    "COUNTERPOINT_TO",
    "REMAINDER_OF",
    "PRODUCED_IN",
    "RELATION_UNKNOWN",
}


@dataclass(frozen=True)
class WriterLease:
    writer: str
    aen_epoch: str
    aen_fence: str
    lease_path: Path
    lease_digest: str

    def assert_g0(self) -> None:
        if self.writer != "MINI/G0":
            raise GraphStoreError("only MINI/G0 may write admitted graph state")
        if not self.lease_path.is_absolute() or not self.lease_path.exists():
            raise GraphStoreError("live absolute writer lease is required")


class Neo4jTruthEngine:
    """The title means admitted graph state, never epistemic or canonical truth."""

    def __init__(self, uri: str, username: str, password: str, database: str = "neo4j"):
        from neo4j import GraphDatabase

        self.driver = GraphDatabase.driver(uri, auth=(username, password))
        self.database = database

    def close(self) -> None:
        self.driver.close()

    def verify_connectivity(self) -> None:
        self.driver.verify_connectivity()

    def migrate(self, statements: list[str], lease: WriterLease) -> None:
        lease.assert_g0()
        with self.driver.session(database=self.database) as session:
            for statement in statements:
                if statement.strip():
                    session.run(statement).consume()

    def admit_snapshot(self, snapshot: dict, lease: WriterLease) -> dict:
        lease.assert_g0()
        nodes = snapshot["nodes"]
        edges = snapshot["edges"]
        for edge in edges:
            validate_edge(edge)
        snapshot_digest = canonical_digest(snapshot)
        with self.driver.session(database=self.database) as session:
            session.execute_write(self._write_snapshot, snapshot, snapshot_digest)
        return {
            "snapshot_id": snapshot["snapshot_id"],
            "snapshot_digest": snapshot_digest,
            "node_count": len(nodes),
            "edge_count": len(edges),
            "writer": lease.writer,
            "aen_epoch": lease.aen_epoch,
            "aen_fence": lease.aen_fence,
            "meaning": "ADMITTED_TYPED_GRAPH_STATE_ONLY",
        }

    @staticmethod
    def _write_snapshot(tx, snapshot: dict, snapshot_digest: str) -> None:
        existing = tx.run(
            "MATCH (s:GraphSnapshot {id: $id}) RETURN s.digest AS digest",
            id=snapshot["snapshot_id"],
        ).single()
        if existing and existing["digest"] != snapshot_digest:
            raise GraphStoreError("immutable snapshot identity collision")
        tx.run(
            """
            MERGE (s:GraphSnapshot {id: $snapshot_id})
            ON CREATE SET s.digest = $digest,
                          s.wave_set_id = $wave_set_id,
                          s.schema_digest = $schema_digest,
                          s.immutable = true
            """,
            snapshot_id=snapshot["snapshot_id"],
            digest=snapshot_digest,
            wave_set_id=snapshot["wave_set_id"],
            schema_digest=snapshot["schema_digest"],
        )
        for node in snapshot["nodes"]:
            label = NODE_LABELS.get(node["kind"])
            if label is None:
                raise GraphStoreError(f"unknown node kind: {node['kind']}")
            tx.run(
                f"""
                MATCH (s:GraphSnapshot {{id: $snapshot_id}})
                MERGE (n:Evidence:`{label}` {{id: $id}})
                ON CREATE SET n += $properties
                MERGE (n)-[:IN_SNAPSHOT]->(s)
                """,
                snapshot_id=snapshot["snapshot_id"],
                id=node["id"],
                properties={key: value for key, value in node.items() if key != "id"},
            )
        for edge in snapshot["edges"]:
            relation_type = edge["edge_kind"]
            if relation_type not in RELATION_TYPES:
                raise GraphStoreError(f"unknown relationship type: {relation_type}")
            tx.run(
                f"""
                MATCH (a:Evidence {{id: $source}}), (b:Evidence {{id: $target}})
                MERGE (a)-[r:`{relation_type}` {{id: $id}}]->(b)
                ON CREATE SET r += $properties
                """,
                source=edge["source_node_id"],
                target=edge["target_node_id"],
                id=edge["id"],
                properties={key: value for key, value in edge.items() if key != "id"},
            )

    def cited_subgraph(self, seed_ids: list[str], max_nodes: int) -> dict:
        query = """
        MATCH (seed:Evidence)
        WHERE seed.id IN $seed_ids
        CALL {
          WITH seed
          MATCH path = (seed)-[rels*0..2]-(neighbor:Evidence)
          WHERE all(rel IN rels WHERE type(rel) IN $relation_types)
          RETURN path
          LIMIT $max_nodes
        }
        RETURN path
        """
        with self.driver.session(database=self.database) as session:
            records = list(
                session.run(
                    query,
                    seed_ids=seed_ids,
                    max_nodes=max_nodes,
                    relation_types=sorted(RELATION_TYPES),
                )
            )
        return {"seed_ids": seed_ids, "records": [record.data() for record in records]}
