// Source-only faulty Creator 3.8.8 fixture. Two renderers share one material asset.
import { _decorator, Component, MeshRenderer, Animation, Color } from 'cc';
const { ccclass, property } = _decorator;
@ccclass('MaterialPulse')
export class MaterialPulse extends Component {
    @property(MeshRenderer) mesh: MeshRenderer | null = null;
    @property(Animation) animation: Animation | null = null;
    private inputLocked = false;
    onEnable() {
        this.animation?.on(Animation.EventType.FINISHED, this.unlock, this);
    }
    pulse() {
        this.inputLocked = true;
        this.mesh?.getSharedMaterial(0)?.setProperty('mainColor', Color.RED);
        this.animation?.play('pulse');
    }
    close() { this.animation?.stop(); this.node.active = false; }
    onDisable() { }
    private unlock() { this.inputLocked = false; }
}
