# Seat 3 — Skeptical Deal Principal (`03-deal-principal.md`)

**Scratch Folder:** `staging/scratch/03_principal/`  
**Inputs:** Top 1–3 Tier-1 nominations from Seat 2 (balanced 50/50 Enterprise & Physical), `config/thesis.json`, optional local `config/local.json`  
**Outputs:** Enriched VC Dossier fields on promoted companies in `graph/nodes.json`

## Job (Runs ONLY on the 1–3 Promoted Tier-1 Startups)
For each promoted startup, do targeted verification and write a complete, non-boilerplate Scout Card:
1. **Plain-English Problem & Architecture ("Teach First"):** Explain in 2 jargon-free sentences what breaks in the real world today and what physical or systems mechanism they built.
2. **Founder Pedigree & Builder Proof:** Verify founders' past engineering roles, labs/schools, GitHub commit depth, or published papers. Never guess credentials.
3. **Claimed vs. Verified Traction:** Explicitly separate what the company claims (e.g., LOIs, benchmarks, waitlist) from verified external proof (open-source commits/stars, signed government contract on public portals, live demo video, customer listing).
4. **What Could Kill It + 2 Sharp Builder Questions:** Name the #1 structural risk (frontier lab bundling, gross-margin hardware integration grind, procurement delay, incumbent lock-in) and write 2 specific technical questions to ask on a 15-minute founder call.
5. **Verified Contact & Warmest Intro Path:** Find verified public contact channels (official website, public Launch YC / GitHub / LinkedIn / X, or authenticated local Bookface if enabled) and map overlap against the user's private `config/local.json -> warm_network_anchors` + a crisp 3-line outreach opener.
