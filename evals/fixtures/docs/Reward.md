# Reward — intentionally stale source-only documentation

Entry point: SaveService.grant in Save.ts. Decision to preserve: each rewardId
commits once. load validates version and coins before persisting; future-version
input is rejected without changing storage. These claims must be checked against source.
