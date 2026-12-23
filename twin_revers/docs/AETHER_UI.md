# Aether Owner Console

## Interface
- Default screen: private mobile-first chat.
- Evolution Readiness reports evidence-backed GROUND / TRACE launch gates; it activates nothing.
- The ecosystem Control Center is hosted separately in the canonical `ecooorg/Aether` repository at https://cc.ecooorg.workers.dev.

## Separation of responsibilities
This repository owns the Reverse agent, authenticated chat Worker, and Evolution Readiness UI. The Aether repository owns shared ecosystem governance, the consolidated execution register, and the read-only cross-project Control Center. The Control Center has a dedicated Worker and isolated KV namespace; it does not use or modify private chat storage.

The Control Center collector reads Reverse state, Genesis population history, and Lab evidence from private Aether-data through a sparse checkout. Only bounded aggregate diagnostics are published to the Control Center Worker. Private ledger rows, candidate source, access tokens, and webhook secrets are never sent to the browser.

The dashboard is read-only. It cannot start experiments, change agent configuration, promote candidates, or alter safety gates.

## Preferred transport: authenticated private chat
The PWA redirects to the Cloudflare Worker-hosted app. The Worker serves static assets and `/config.js` publicly; only `/api/*` requires the owner session. Chat is same-origin, authenticates through GitHub OAuth and stores AES-GCM encrypted messages in private Cloudflare KV. The OAuth token stays inside an encrypted HttpOnly session cookie; the browser never receives GitHub, Gemini, webhook or encryption keys.

Messages are encrypted before being passed as Actions workflow inputs. The runner decrypts them only for Aether reasoning and posts the response to the Worker using a separate webhook secret. The API is owner-only and rate-limited.

## Legacy diagnostics compatibility
The previous diagnostics routes and static dashboard assets may remain in this repository temporarily for compatibility during the Control Center migration. New diagnostics development, collector runs, and public navigation must use the canonical Aether implementation at https://cc.ecooorg.workers.dev.
