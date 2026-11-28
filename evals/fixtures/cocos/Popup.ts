// Source-only fixture for Creator 3.8.8; not a runnable project.
import { _decorator, Component, EventTarget } from 'cc';
const { ccclass } = _decorator;
export const rewards = new EventTarget();
@ccclass('Popup')
export class Popup extends Component {
    onEnable() { rewards.on('changed', this.refresh, this); }
    onDisable() { }
    private refresh() { console.log('refresh'); }
}
