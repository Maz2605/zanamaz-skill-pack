// Source-only fixture; not a runnable Unity project.
using System;
using UnityEngine;
public static class Rewards { public static event Action Changed; public static void Emit() => Changed?.Invoke(); }
public sealed class Popup : MonoBehaviour
{
    private void OnEnable() { Rewards.Changed += Refresh; }
    private void OnDisable() { }
    private void Refresh() { Debug.Log("refresh"); }
}
