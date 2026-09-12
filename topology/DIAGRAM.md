# Topology diagram

```mermaid
flowchart LR
  Mini[Mini canon worktree + AEN book]
  Air[Air complement / replica dest]
  Pkg[Desktop/GbotAR0 package]
  Box[GbotAR0 computer /home/box/GbotAR0]
  Mini -->|one-way replica when live| Air
  Mini -->|writes package| Pkg
  Pkg -->|mirror-export + CopyToBox| Box
```
