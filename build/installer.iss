; SPDX-License-Identifier: Apache-2.0
#define AppVersion "0.1.0-preview.2"
[Setup]
AppId={{23A4EAE0-CF29-472B-9673-18C59D9B683F}
AppName=Pulsar Workbench
AppVersion={#AppVersion}
AppPublisher=Pulsar Workbench contributors
AppPublisherURL=https://github.com/hungle2006/pulsar-workbench
DefaultDirName={localappdata}\PulsarWorkbench
DefaultGroupName=Pulsar Workbench
DisableDirPage=yes
UsePreviousAppDir=no
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\build-output\release
OutputBaseFilename=PulsarWorkbenchSetup-{#AppVersion}
SetupIconFile=..\assets\pulsar.ico
UninstallDisplayIcon={app}\pulsar.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
CloseApplications=no
RestartApplications=no
DisableProgramGroupPage=yes
Uninstallable=yes
[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Shortcuts"
[Files]
Source: "..\build-output\PulsarWorkbench\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
[Dirs]
Name: "{app}\Inbox"
Name: "{app}\workspace"
Name: "{app}\state"
[Icons]
Name: "{group}\Pulsar Workbench"; Filename: "{app}\PulsarWorkbench.exe"; IconFilename: "{app}\pulsar.ico"; WorkingDir: "{app}"
Name: "{userdesktop}\Pulsar Workbench"; Filename: "{app}\PulsarWorkbench.exe"; IconFilename: "{app}\pulsar.ico"; WorkingDir: "{app}"; Tasks: desktopicon
[Run]
Filename: "{app}\PulsarWorkbench.exe"; Description: "Open Pulsar Workbench"; Flags: nowait postinstall skipifsilent unchecked
