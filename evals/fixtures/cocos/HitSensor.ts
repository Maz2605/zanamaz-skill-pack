// Source-only faulty Creator 3.8.8 fixture; 3D gameplay, not the HUD minigame.
import { _decorator, Component, BoxCollider, Contact2DType } from 'cc';
const { ccclass, property } = _decorator;
@ccclass('HitSensor')
export class HitSensor extends Component {
    @property(BoxCollider) hitbox: BoxCollider | null = null;
    private hits = 0;
    onEnable() {
        this.hitbox?.on(Contact2DType.BEGIN_CONTACT, () => this.recordHit(), this);
    }
    onDisable() {
        this.hitbox?.off(Contact2DType.BEGIN_CONTACT, () => this.recordHit(), this);
    }
    private recordHit() { this.hits++; }
}
