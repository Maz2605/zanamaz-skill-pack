// Source-only, intentionally faulty Creator 3.8.8 fixture. Not a runnable project.
import { _decorator, Component, Camera, Node, Vec2, geometry, PhysicsSystem } from 'cc';
const { ccclass, property } = _decorator;
@ccclass('WorldMarker')
export class WorldMarker extends Component {
    @property(Node) target: Node | null = null;
    @property(Camera) gameCamera: Camera | null = null;
    update() {
        if (this.target) this.node.setPosition(this.target.worldPosition);
    }
    pick(screenPoint: Vec2) {
        if (!this.gameCamera) return false;
        const ray = new geometry.Ray();
        this.gameCamera.screenPointToRay(screenPoint.x, screenPoint.y, ray);
        return PhysicsSystem.instance.raycastClosest(ray);
    }
}
