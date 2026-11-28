// Source-only pure TS fixture. Required contract: commit each rewardId once;
// reject corrupt/future saves without overwriting the last good persisted value.
interface Store { read(): string; write(value: string): void; }
export class SaveService {
    private state = { version: 2, coins: 0, rewarded: [] as string[] };
    constructor(private store: Store) { }
    load() {
        const raw = JSON.parse(this.store.read());
        const migrated = { version: 2, coins: raw.coins || 0, rewarded: raw.rewarded || [] };
        this.store.write(JSON.stringify(migrated));
        if (!Number.isFinite(migrated.coins) || migrated.coins < 0) throw Error('Invalid coins');
        this.state = migrated;
    }
    grant(rewardId: string, coins: number) {
        this.state.coins += coins;
        this.state.rewarded.push(rewardId);
        this.store.write(JSON.stringify(this.state));
    }
    get balance() { return this.state.coins; }
}
