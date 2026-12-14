# Gesture Controlled Virtual Mouse

> Gesture Controlled Virtual Mouse makes human computer interaction simple by making use of Hand Gestures and Voice Commands. The computer requires almost no direct contact. All i/o operations can be virtually controlled by using static and dynamic hand gestures along with a voice assistant. This project makes use of the state-of-art Machine Learning and Computer Vision algorithms to recognize hand gestures and voice commands, which works smoothly without any additional hardware requirements. It leverages models such as CNN implemented by [MediaPipe](https://github.com/google/mediapipe) running on top of pybind11. It consists of two modules: One which works direct on hands by making use of MediaPipe Hand detection, and other which makes use of Gloves of any uniform color. Currently it works on Windows platform.

**Current implementation** — This version uses a webcam for bare-hand tracking and an optional microphone for offline voice commands. It supports the mouse actions listed below. Glove tracking and general system I/O control are outside this version’s scope.

[Windows setup](#get-started-on-windows) · [Gesture guide](#gesture-guide) · [Voice controls](#optional-offline-voice-controls)

## Features

- **Practice mode** shows the gestures the app detects without moving your desktop cursor.
- **Live mode** starts paused and releases a held drag if the camera loses track of your hand.
- **Local processing** keeps camera frames and microphone audio on your computer.

## Get started on Windows

Use Python 3.11 or 3.12 (64-bit), a webcam and a desktop session. Download the [project ZIP](https://github.com/kantamani67/GestureControlledVirtualMouse/archive/refs/heads/main.zip), extract it and open PowerShell in the folder containing `airpointer.py`.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe airpointer.py
```

Replace `-3.12` with `-3.11` if needed. The first launch shows a mirrored camera preview and logs gestures on screen. It leaves your system mouse alone. If another camera opens, append `--camera 1`.

## Gesture guide

Hold one open hand in view. Move the base of your middle finger inside the outlined rectangle. Separate your thumb from all fingertips between gestures.

| Action | Gesture |
| --- | --- |
| Move | Move your open hand across the rectangle |
| Left click | Briefly pinch thumb and index, then release |
| Right click | Briefly pinch thumb and middle finger, then release |
| Drag | Hold the index pinch for 0.45 seconds, move your hand, then release |
| Select multiple items | Start a drag on empty space and draw a selection rectangle in a supported app |
| Scroll | Pinch thumb and ring finger and move vertically |

Short clicks take 75–449 milliseconds. The pointer holds still during a short pinch. An open hand rearms the controller after tracking loss.

## Enable desktop control

```powershell
.\.venv\Scripts\python.exe airpointer.py --live
```

Live mode starts paused. Focus the camera window and press **Space** to resume or pause. **Q** or **Esc** exits while that window has focus. If another application takes focus, use Alt+Tab to return. Moving the physical mouse to a screen corner triggers PyAutoGUI's fail-safe on its next pointer action. Tracking loss releases a held drag. Use the primary monitor.

## Optional offline voice controls

Download a small English model from [Vosk](https://alphacephei.com/vosk/models) and extract it under `models`. Point the command at the folder containing `am` and `conf`.

```powershell
.\.venv\Scripts\python.exe -m pip install -r voice-requirements.txt
.\.venv\Scripts\python.exe airpointer.py --voice models\vosk-model-small-en-us-0.15
```

Add `--live` after practice. Say **pause**, **resume** or **stop** to control the session. With the open hand tracked, say **click**, **right click**, **double click**, **scroll up** or **scroll down**. Use a microphone supporting 16 kHz mono input. Linux installations also need PortAudio. A restricted vocabulary can misinterpret background speech. Leave voice disabled in noisy settings.

Camera frames and audio are processed locally. The app does not save recordings. Voice mode keeps listening while paused so it can recognize resume. Exit to close both devices.

## How it works

MediaPipe Hands provides 21 landmarks. The controller divides each fingertip gap by palm width, starts a pinch below 0.30 and ends it above 0.48. Separate thresholds reduce repeated clicks when a hand shakes. Exponential smoothing reduces pointer jitter. OpenCV draws the preview, and PyAutoGUI sends actions only in live mode.

Run the hardware-independent tests from the project root.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The tests cover gesture timing, scroll direction, tracking loss, practice mode, button release and voice command mapping. Camera, microphone and actual cursor behavior require a local desktop check.

[GitHub · @kantamani67](https://github.com/kantamani67)
