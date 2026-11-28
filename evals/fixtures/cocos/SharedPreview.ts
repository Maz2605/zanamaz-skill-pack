// Source-only Creator 3.8.8 fixture. Consumer A and B request the same asset path.
import { _decorator, Component, resources, Texture2D, assetManager } from 'cc';
const { ccclass } = _decorator;
declare function displayTexture(owner: Component, texture: Texture2D): void;
@ccclass('SharedPreview')
export class SharedPreview extends Component {
    private texture: Texture2D | null = null;
    open(path: string) {
        resources.load(path, Texture2D, (error, asset) => {
            if (error) return;
            this.texture = asset;
            displayTexture(this, asset);
        });
    }
    close() {
        if (this.texture) assetManager.releaseAsset(this.texture);
        this.texture = null;
        this.node.active = false;
    }
}
// Reproduction to verify in Creator: A.open('shared'), B.open('shared'),
// A.close() while B still displays; also close/scene-change before load completes.
