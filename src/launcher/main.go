// SPDX-License-Identifier: Apache-2.0
//go:build windows

package main

import (
    "os"
    "os/exec"
    "path/filepath"
    "syscall"
    "unsafe"
)

func notice(text string) {
    p, _ := syscall.UTF16PtrFromString(text)
    title, _ := syscall.UTF16PtrFromString("Pulsar Workbench")
    syscall.NewLazyDLL("user32.dll").NewProc("MessageBoxW").Call(0,
        uintptr(unsafe.Pointer(p)), uintptr(unsafe.Pointer(title)), 0x10)
}

func main() {
    here, err := os.Executable()
    if err != nil { notice("Unable to locate Pulsar."); return }
    root := filepath.Dir(here)
    engine := filepath.Join(root, "PulsarEngine.exe")
    info, err := os.Lstat(engine)
    if err != nil || !info.Mode().IsRegular() {
        notice("PulsarEngine.exe is missing. Reinstall from the official release."); return
    }
    command := exec.Command(engine, "--island-ui")
    command.Dir = root
    command.SysProcAttr = &syscall.SysProcAttr{HideWindow: true, CreationFlags: 0x08000000}
    if err = command.Start(); err != nil {
        notice("Could not open Pulsar. Verify your installed release."); return
    }
    _ = command.Process.Release()
}
