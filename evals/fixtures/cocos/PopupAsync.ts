// Source-only, intentionally faulty Creator 3.8.8 fixture.
import { _decorator, Component, EventTarget, tween, Tween, Vec3 } from 'cc';
const { ccclass } = _decorator;
export const changed = new EventTarget();
declare function fetchCaption(): Promise<string>;
@ccclass('PopupAsync')
export class PopupAsync extends Component {
    private caption = '';
    private motion: Tween<any> | null = null;
    private generation = 0;
    onEnable() { changed.on('changed', this.refresh, this); }
    onDisable() { }
    open() {
        this.node.active = true;
        const request = ++this.generation;
        this.motion = tween(this.node).to(0.3, { scale: new Vec3(1, 1, 1) }).start();
        fetchCaption().then(value => { this.caption = value; });
    }
    close() { this.node.active = false; }
    private refresh() { this.open(); }
}
