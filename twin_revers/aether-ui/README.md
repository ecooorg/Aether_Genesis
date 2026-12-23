# Aether Owner Console

The mobile-first PWA in this repository contains the private Aether chat and evidence-backed Evolution Readiness view.

## Control Center

The canonical ecosystem Control Center has moved to the Aether repository and is served at https://cc.ecooorg.workers.dev. Its source, dedicated Worker, read-only diagnostics collector, and execution register are maintained in `ecooorg/Aether`.

## Chat and Evolution Readiness

The authenticated chat Worker and Evolution Readiness interface remain in this repository. They are independent of the Control Center runtime. The chat service stores encrypted private conversation data; the Control Center does not access or modify that data.
