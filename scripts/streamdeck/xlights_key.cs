// Stream Deck key: bring a running xLights to the front, or start it.
// Build (no console window, so nothing flashes up when the key is pressed):
//   C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe /target:winexe /out:%LOCALAPPDATA%\StreamDeckKeys\xlights_key.exe xlights_key.cs
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Runtime.InteropServices;

static class XLightsKey {
    const string Exe = @"C:\Program Files\xlights\xLights.exe";
    delegate bool EnumProc(IntPtr h, IntPtr l);
    [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc cb, IntPtr l);
    [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
    [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
    [DllImport("user32.dll")] static extern IntPtr GetWindow(IntPtr h, uint cmd);
    [DllImport("user32.dll")] static extern int GetWindowTextLength(IntPtr h);
    [DllImport("user32.dll")] static extern bool IsIconic(IntPtr h);
    [DllImport("user32.dll")] static extern bool ShowWindow(IntPtr h, int cmd);
    [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr h);
    [DllImport("user32.dll")] static extern IntPtr GetLastActivePopup(IntPtr h);
    [DllImport("user32.dll")] static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);

    static int Main() {
        var pids = new HashSet<uint>();
        bool starting = false;
        foreach (var p in Process.GetProcessesByName("xLights")) {
            pids.Add((uint)p.Id);
            try { if ((DateTime.Now - p.StartTime).TotalSeconds < 60) starting = true; } catch { }
        }
        // EnumWindows goes front to back, so with several copies open the last used one wins.
        IntPtr found = IntPtr.Zero;
        if (pids.Count > 0)
            EnumWindows((h, l) => {
                uint pid; GetWindowThreadProcessId(h, out pid);
                if (!pids.Contains(pid) || !IsWindowVisible(h) || GetWindow(h, 4) != IntPtr.Zero || GetWindowTextLength(h) == 0) return true;
                found = h; return false;
            }, IntPtr.Zero);

        if (found != IntPtr.Zero) {
            if (IsIconic(found)) ShowWindow(found, 9);
            IntPtr popup = GetLastActivePopup(found);          // an open dialog, if there is one
            IntPtr target = IsWindowVisible(popup) ? popup : found;
            if (!SetForegroundWindow(target)) {                // Windows blocks background apps; a key event lifts that
                keybd_event(0x87, 0, 0, UIntPtr.Zero); keybd_event(0x87, 0, 2, UIntPtr.Zero); // F24, unused
                SetForegroundWindow(target);
            }
            return 0;
        }
        if (starting) return 0;                                // pressed twice while it loads
        Process.Start(new ProcessStartInfo(Exe) { UseShellExecute = true, WorkingDirectory = Path.GetDirectoryName(Exe) });
        return 0;
    }
}
