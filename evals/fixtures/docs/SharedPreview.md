# SharedPreview — intentionally stale source-only documentation

Entry points: SharedPreview.open/close in SharedPreview.ts.
Decision to preserve: shared texture remains valid until the last consumer closes.
Claimed implementation: registry owns texture refs; close cancels old completion;
release occurs after the last consumer. No runtime/import/scene checks performed.
