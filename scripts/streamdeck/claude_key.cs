// Stream Deck key: bring the terminal running Claude Code to the front, or start "ccs teams" in a new terminal tab.
// Built with /define:NEW (claude_new_key.exe) it always starts another session; so does passing --new.
// Build (no console window):
//   C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe /target:winexe /out:%LOCALAPPDATA%\StreamDeckKeys\claude_key.exe claude_key.cs
//   ...csc.exe /target:winexe /define:NEW /out:%LOCALAPPDATA%\StreamDeckKeys\claude_new_key.exe claude_key.cs
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Runtime.InteropServices;

static class ClaudeKey {
    static readonly string Project = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.UserProfile), @"PycharmProjects\xlights-mcp-server");
    const string Command = "ccs teams";
    delegate bool EnumProc(IntPtr h, IntPtr l);
    [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc cb, IntPtr l);
    [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
    [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
    [DllImport("user32.dll")] static extern IntPtr GetWindow(IntPtr h, uint cmd);
    [DllImport("user32.dll")] static extern int GetWindowTextLength(IntPtr h);
    [DllImport("user32.dll")] static extern bool IsIconic(IntPtr h);
    [DllImport("user32.dll")] static extern bool ShowWindow(IntPtr h, int cmd);
    [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr h);
    [DllImport("user32.dll")] static extern void keybd_event(byte vk, byte scan, uint flags, UIntPtr extra);

    // The Claude desktop app is claude.exe too, so go by the CLI's install path.
    static bool CliRunning() {
        string cli = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.UserProfile), @".local\bin\claude.exe");
        foreach (var p in Process.GetProcessesByName("claude"))
            try { if (string.Equals(p.MainModule.FileName, cli, StringComparison.OrdinalIgnoreCase)) return true; } catch { }
        return false;
    }

    static IntPtr TerminalWindow() {
        var pids = new HashSet<uint>();
        foreach (var p in Process.GetProcessesByName("WindowsTerminal")) pids.Add((uint)p.Id);
        IntPtr found = IntPtr.Zero;
        EnumWindows((h, l) => {
            uint pid; GetWindowThreadProcessId(h, out pid);
            if (!pids.Contains(pid) || !IsWindowVisible(h) || GetWindow(h, 4) != IntPtr.Zero || GetWindowTextLength(h) == 0) return true;
            found = h; return false;
        }, IntPtr.Zero);
        return found;
    }

    static int Main(string[] args) {
#if NEW
        bool forceNew = true;
#else
        bool forceNew = args.Length > 0 && args[0] == "--new";
#endif
        IntPtr w = !forceNew && CliRunning() ? TerminalWindow() : IntPtr.Zero;
        if (w != IntPtr.Zero) {
            if (IsIconic(w)) ShowWindow(w, 9);
            if (!SetForegroundWindow(w)) {
                keybd_event(0x87, 0, 0, UIntPtr.Zero); keybd_event(0x87, 0, 2, UIntPtr.Zero); // F24, unused
                SetForegroundWindow(w);
            }
            return 0;
        }
        string wt = Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), @"Microsoft\WindowsApps\wt.exe");
        var si = new ProcessStartInfo(wt, "-w 0 new-tab -d \"" + Project + "\" powershell.exe -NoExit -Command \"" + Command + "\"") { UseShellExecute = false };
        // Do not hand a new session the settings of another one.
        var drop = new List<string>();
        foreach (string k in si.EnvironmentVariables.Keys)
            if (k.StartsWith("claude", StringComparison.OrdinalIgnoreCase)) drop.Add(k);
        foreach (string k in drop) si.EnvironmentVariables.Remove(k);
        Process.Start(si);
        return 0;
    }
}
