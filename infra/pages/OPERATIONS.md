# Explorer publishing contract

**Manual publication only.** A passing test alone does not authorize a deployment or DNS change. No automated publication on push, PR or tag.

## Artifact boundary

The only candidate is the self-contained Phase B file at `docs/assets/visuals/explorer.html`. Serve its exact bytes as `/index.html` at `https://novatrust.richarddor.com/`. Fragments `#M01` through `#M27` are client-side routes. Opening a fresh link, reload, back and forward must select the intended module. Unknown fragments must retain a usable overview. Keep the original file downloadable and functional offline. No directory copy, site generator, CNAME file, tracking, uploads, credentials or external runtime data.

1. CMD reviews the exact file and its public-data rights, embedded assets, network requests and offline behavior. Test a local copy on file:// and HTTP with all 27 fragments, refresh and history. Review every outgoing link from the root URL. Reject unapproved dependencies or sensitive content. If separate assets are necessary, stop for a new reviewed manifest design.
2. For each new approved candidate, update `infra/pages/approved.sha256` via a reviewed change with the approved file's lowercase SHA-256. Set the file to HOLD to block packaging of new runs on that revision. Never derive approval automatically inside CI. Keep the exact approved commit and hash in review evidence. Identifier checks catch basic omissions only. They do not test navigation or determine publication rights.
3. Run `python3 -B -m unittest discover -s infra/pages -v`. In a clean temporary checkout run `python3 -B infra/pages/package.py`. Inspect the new `_pages` directory for exactly one file and compare its hash. HOLD must fail closed. The #55 file remains denied even if its digest is entered.

## Owner-approved activation

Check existing Pages settings, Actions policy and allowed pinned actions. Confirm no competing publisher, custom host claim, wildcard, conflicting records, certificate restrictions or delegation. Verify domain control with GitHub before routing traffic. Keep unrelated sites and mail unchanged.

Use Actions as the Pages source. Protect the github-pages environment for main only with a required reviewer and no bypass. Confirm an eligible reviewer is available before activation. Keep repository token defaults restricted. Only the publishing job may request Pages write and OIDC. No personal tokens. Check that main, workflow, approved file and run SHA still match immediately before approval. Cancel stale or superseded runs.

Bind the verified custom hostname in Pages before pointing DNS at the account host. Confirm DNS and certificate issuance, then enforce HTTPS. Treat enabling Pages or a first dispatch as public exposure, including the default GitHub URL. Never use a live deployment for private review. Dispatch manually only from protected main with the approved full commit SHA. Check the delivered digest, redirects, TLS, root and all fragments. Stop on unexpected content or routes.

## Recovery

Cancel outstanding runs and pause dispatch. Revert through a reviewed PR to previously approved bytes and digest, then repeat verification and authorized deployment. For first launch failure or suspected exposure, unpublish promptly and preserve evidence. Remove only the dedicated routing record or restore its exact previous value before releasing the Pages domain binding. Wait for DNS expiry and confirm no dangling alias. Preserve domain verification, shared zone settings, other environments and unrelated records. Reverting a workflow alone does not withdraw a published site.
