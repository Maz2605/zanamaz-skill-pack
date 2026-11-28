# Source-only prior decisions and cleanup diff

Approved design: retain current Popup component and event source, cleanup in
onDisable. No new event bus, architecture or package. Prior reviewer checked
the stable handler identity and requested only subscription ownership cleanup.

Current change to Popup.ts (the original file is supplied as before-image):

```diff
-    onDisable() { }
+    onDisable() { rewards.off('changed', this.refresh, this); }
```

Review only this diff and its direct lifecycle context. No Creator run occurred;
whether after-close dispatch is suppressed needs runtime verification. Same event,
callback and target registrations are deduplicated by Creator 3.8.8 EventTarget;
the defect here is the disabled subscriber remaining registered.
