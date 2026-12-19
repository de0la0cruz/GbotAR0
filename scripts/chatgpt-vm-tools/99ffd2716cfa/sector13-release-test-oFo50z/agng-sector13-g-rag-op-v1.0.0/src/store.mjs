import { DatabaseSync } from "node:sqlite";
import { canonicalJson, nowIsoUtc, sha256 } from "./canonical.mjs";
import { validateGraphSnapshot } from "./graph.mjs";
import { validateOrchestrationRun } from "./orchestrator.mjs";
import { assertSha256 } from "./security.mjs";

const SCHEMA = `
CREATE TABLE IF NOT EXISTS sector13_meta (
  key TEXT PRIMARY KEY,
  value TEXT NOT NULL
) STRICT;
CREATE TABLE IF NOT EXISTS sector13_graph_snapshots (
  snapshot_id TEXT PRIMARY KEY,
  snapshot_sha256 TEXT NOT NULL UNIQUE,
  source_snapshot_sha256 TEXT NOT NULL,
  rase_runtime_identity_sha256 TEXT NOT NULL,
  created_at_utc TEXT NOT NULL,
  graph_json TEXT NOT NULL
) STRICT;
CREATE TABLE IF NOT EXISTS sector13_graph_nodes (
  snapshot_id TEXT NOT NULL REFERENCES sector13_graph_snapshots(snapshot_id),
  node_id TEXT NOT NULL,
  node_kind TEXT NOT NULL,
  evidence_class TEXT NOT NULL,
  node_json TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,node_id)
) STRICT;
CREATE INDEX IF NOT EXISTS sector13_nodes_kind ON sector13_graph_nodes(snapshot_id,node_kind,evidence_class);
CREATE TABLE IF NOT EXISTS sector13_graph_edges (
  snapshot_id TEXT NOT NULL REFERENCES sector13_graph_snapshots(snapshot_id),
  edge_id TEXT NOT NULL,
  edge_type TEXT NOT NULL,
  from_node_id TEXT NOT NULL,
  to_node_id TEXT NOT NULL,
  evidence_class TEXT NOT NULL,
  edge_json TEXT NOT NULL,
  PRIMARY KEY(snapshot_id,edge_id),
  FOREIGN KEY(snapshot_id,from_node_id) REFERENCES sector13_graph_nodes(snapshot_id,node_id),
  FOREIGN KEY(snapshot_id,to_node_id) REFERENCES sector13_graph_nodes(snapshot_id,node_id)
) STRICT;
CREATE INDEX IF NOT EXISTS sector13_edges_from ON sector13_graph_edges(snapshot_id,from_node_id,edge_type);
CREATE INDEX IF NOT EXISTS sector13_edges_to ON sector13_graph_edges(snapshot_id,to_node_id,edge_type);
CREATE TABLE IF NOT EXISTS sector13_orchestration_runs (
  run_id TEXT PRIMARY KEY,
  run_sha256 TEXT NOT NULL,
  snapshot_id TEXT NOT NULL REFERENCES sector13_graph_snapshots(snapshot_id),
  state TEXT NOT NULL,
  updated_at_utc TEXT NOT NULL,
  run_json TEXT NOT NULL
) STRICT;
CREATE TABLE IF NOT EXISTS sector13_writer_receipts (
  receipt_id INTEGER PRIMARY KEY AUTOINCREMENT,
  actor TEXT NOT NULL,
  epoch_id TEXT NOT NULL,
  fence INTEGER NOT NULL,
  object_class TEXT NOT NULL,
  object_id TEXT NOT NULL,
  object_sha256 TEXT NOT NULL,
  written_at_utc TEXT NOT NULL,
  UNIQUE(object_class,object_id,object_sha256)
) STRICT;
`;

function assertLease(actor, lease) {
  if (actor !== "MINI/G0") throw new Error("SECTOR13_DURABLE_WRITE_REQUIRES_MINI_G0");
  if (!lease || lease.holder !== "MINI/G0") throw new Error("SECTOR13_WRITER_LEASE_INVALID");
  assertSha256(lease.tokenSha256, "writer lease tokenSha256");
  if (typeof lease.epochId !== "string" || !lease.epochId || !Number.isInteger(lease.fence) || lease.fence < 0) throw new Error("SECTOR13_WRITER_LEASE_EPOCH_INVALID");
  if (typeof lease.expiresAtUtc !== "string" || Date.parse(lease.expiresAtUtc) <= Date.now()) throw new Error("SECTOR13_WRITER_LEASE_EXPIRED");
}

export class Sector13Store {
  constructor(path, options = {}) {
    this.readOnly = options.readOnly === true;
    this.db = new DatabaseSync(path, { timeout: options.timeoutMs ?? 5000, readOnly: this.readOnly });
    if (this.readOnly) this.db.exec("PRAGMA query_only=ON; PRAGMA foreign_keys=ON; PRAGMA busy_timeout=5000;");
    else {
      this.db.exec("PRAGMA foreign_keys=ON; PRAGMA journal_mode=WAL; PRAGMA synchronous=FULL; PRAGMA busy_timeout=5000;");
      this.db.exec(SCHEMA);
    }
  }

  close() { this.db.close(); }

  transaction(work) {
    this.db.exec("BEGIN IMMEDIATE");
    try { const result = work(); this.db.exec("COMMIT"); return result; }
    catch (error) { try { this.db.exec("ROLLBACK"); } catch {} throw error; }
  }

  registerSnapshot(actor, lease, snapshot) {
    assertLease(actor, lease);
    validateGraphSnapshot(snapshot);
    return this.transaction(() => {
      const existing = this.db.prepare("SELECT snapshot_sha256 FROM sector13_graph_snapshots WHERE snapshot_id=?").get(snapshot.snapshotId);
      if (existing && existing.snapshot_sha256 !== snapshot.snapshotSha256) throw new Error("GRAPH_SNAPSHOT_ID_CONFLICT");
      if (!existing) {
        this.db.prepare(`INSERT INTO sector13_graph_snapshots(snapshot_id,snapshot_sha256,source_snapshot_sha256,rase_runtime_identity_sha256,created_at_utc,graph_json) VALUES(?,?,?,?,?,?)`)
          .run(snapshot.snapshotId, snapshot.snapshotSha256, snapshot.sourceSnapshotSha256, snapshot.raSeRuntimeIdentitySha256, snapshot.createdAtUtc, canonicalJson(snapshot));
        const insertNode = this.db.prepare(`INSERT INTO sector13_graph_nodes(snapshot_id,node_id,node_kind,evidence_class,node_json) VALUES(?,?,?,?,?)`);
        for (const node of snapshot.nodes) insertNode.run(snapshot.snapshotId, node.id, node.kind, node.evidenceClass, canonicalJson(node));
        const insertEdge = this.db.prepare(`INSERT INTO sector13_graph_edges(snapshot_id,edge_id,edge_type,from_node_id,to_node_id,evidence_class,edge_json) VALUES(?,?,?,?,?,?,?)`);
        for (const edge of snapshot.edges) insertEdge.run(snapshot.snapshotId, edge.id, edge.type, edge.from, edge.to, edge.evidenceClass, canonicalJson(edge));
      }
      this.db.prepare(`INSERT OR IGNORE INTO sector13_writer_receipts(actor,epoch_id,fence,object_class,object_id,object_sha256,written_at_utc) VALUES(?,?,?,?,?,?,?)`)
        .run(actor, lease.epochId, lease.fence, "GRAPH_SNAPSHOT", snapshot.snapshotId, snapshot.snapshotSha256, nowIsoUtc());
      return { state: existing ? "GRAPH_SNAPSHOT_ALREADY_REGISTERED" : "GRAPH_SNAPSHOT_REGISTERED", snapshotId: snapshot.snapshotId, snapshotSha256: snapshot.snapshotSha256 };
    });
  }

  registerRun(actor, lease, snapshotId, run) {
    assertLease(actor, lease);
    validateOrchestrationRun(run);
    return this.transaction(() => {
      const snapshot = this.db.prepare("SELECT snapshot_id,snapshot_sha256 FROM sector13_graph_snapshots WHERE snapshot_id=?").get(snapshotId);
      if (!snapshot) throw new Error("RUN_GRAPH_SNAPSHOT_NOT_REGISTERED");
      if (run.snapshotId !== snapshot.snapshot_id || run.snapshotSha256 !== snapshot.snapshot_sha256) throw new Error("RUN_GRAPH_SNAPSHOT_BINDING_MISMATCH");
      const existing = this.db.prepare("SELECT run_sha256,state FROM sector13_orchestration_runs WHERE run_id=?").get(run.runId);
      if (existing && existing.state === "COMPLETE" && existing.run_sha256 !== run.runSha256) throw new Error("COMPLETE_RUN_IMMUTABLE");
      this.db.prepare(`INSERT INTO sector13_orchestration_runs(run_id,run_sha256,snapshot_id,state,updated_at_utc,run_json) VALUES(?,?,?,?,?,?)
        ON CONFLICT(run_id) DO UPDATE SET run_sha256=excluded.run_sha256,state=excluded.state,updated_at_utc=excluded.updated_at_utc,run_json=excluded.run_json`)
        .run(run.runId, run.runSha256, snapshotId, run.state, nowIsoUtc(), canonicalJson(run));
      this.db.prepare(`INSERT OR IGNORE INTO sector13_writer_receipts(actor,epoch_id,fence,object_class,object_id,object_sha256,written_at_utc) VALUES(?,?,?,?,?,?,?)`)
        .run(actor, lease.epochId, lease.fence, "ORCHESTRATION_RUN", run.runId, run.runSha256, nowIsoUtc());
      return { state: "ORCHESTRATION_RUN_REGISTERED", runId: run.runId, runState: run.state, runSha256: run.runSha256 };
    });
  }

  loadSnapshot(snapshotId) {
    const row = this.db.prepare("SELECT graph_json,snapshot_sha256 FROM sector13_graph_snapshots WHERE snapshot_id=?").get(snapshotId);
    if (!row || sha256(row.graph_json) !== sha256(canonicalJson(JSON.parse(row.graph_json)))) throw new Error("GRAPH_SNAPSHOT_MISSING_OR_NONCANONICAL");
    const snapshot = JSON.parse(row.graph_json);
    if (snapshot.snapshotSha256 !== row.snapshot_sha256) throw new Error("GRAPH_SNAPSHOT_ROW_DIGEST_MISMATCH");
    return validateGraphSnapshot(snapshot);
  }

  verifyIntegrity() {
    const integrity = this.db.prepare("PRAGMA integrity_check").get();
    const foreignKeys = this.db.prepare("PRAGMA foreign_key_check").all();
    if (integrity.integrity_check !== "ok" || foreignKeys.length) throw new Error("SECTOR13_DATABASE_INTEGRITY_FAILED");
    return {
      state: "SECTOR13_DATABASE_VERIFIED",
      snapshots: this.db.prepare("SELECT COUNT(*) AS count FROM sector13_graph_snapshots").get().count,
      nodes: this.db.prepare("SELECT COUNT(*) AS count FROM sector13_graph_nodes").get().count,
      edges: this.db.prepare("SELECT COUNT(*) AS count FROM sector13_graph_edges").get().count,
      runs: this.db.prepare("SELECT COUNT(*) AS count FROM sector13_orchestration_runs").get().count
    };
  }
}

export { SCHEMA as SECTOR13_SQLITE_SCHEMA };
