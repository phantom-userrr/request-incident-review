# Task 3 — replace five draft lines
Why 1: Storage endpoint was changed from delivery-store to delivery-stroe.
Why 2: Pre-release checks validate only JSON syntax, not endpoint connectivity.
Root cause: Release policy permits activation without a staging connectivity check.
Action 1: Previous configuration has been restored.
Action 2: Update/read-back is passed.
