-- Additive only. Apply to the existing Sector 12 SQLite database through the
-- current G0 single-writer migration path after a supported consistent backup.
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
