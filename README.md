# AirPointer

Control a desktop pointer with one hand and a webcam. AirPointer tracks the base of your middle finger so you can pinch without moving the pointer with your fingertips. Try the gestures in practice mode before enabling desktop input.

## Animated demonstrations

Expand a control to see the hand movement and its effect side by side. Try it in **practice mode** first.

These silent loops are AI illustrations with simulated desktop responses. The dots show MediaPipe hand landmarks. The yellow marker highlights the point or fingertips used for each action. The clips are not webcam recordings.

### Mouse and session controls

<details open>
<summary><strong>01 · Move the cursor</strong></summary>

Open your hand and move it inside the tracking rectangle. The pointer follows the base of your middle finger.

![An open palm rises and falls while the pointer follows its path.](demo/move.gif)

</details>

<details>
<summary><strong>02 · Pause and resume · keyboard</strong></summary>

Focus the preview and press **Space**. The pointer stays still even when your hand moves. Press **Space** again to resume. With voice enabled, you can also say **pause** or **resume**.

![The hand moves while the paused pointer stays fixed, then tracking resumes.](demo/pause.gif)

</details>

<details>
<summary><strong>03 · Left click</strong></summary>

Briefly touch your thumb to your index finger. Release to select an item.

![An index pinch selects the Projects folder.](demo/left.gif)

</details>

<details>
<summary><strong>04 · Right click</strong></summary>

Briefly touch your thumb to your middle finger. Release to open the context menu.

![A middle finger pinch opens a folder menu.](demo/right.gif)

</details>

<details>
<summary><strong>05 · Double click · optional voice</strong></summary>

Start AirPointer with the [offline voice model](#optional-offline-voice-controls). Keep your hand open over the item and say **double click**.

![A voice command opens the Projects folder.](demo/double.gif)

</details>

<details>
<summary><strong>06 · Scroll vertically</strong></summary>

Touch your thumb to your ring finger. Hold the pinch and move your hand up or down. Separate your fingers to stop.

![A ring finger pinch moves up to reveal earlier entries in a list.](demo/scroll.gif)

</details>

<details>
<summary><strong>07 · Drag and drop</strong></summary>

Point at an item, then hold your thumb and index finger together for at least **0.45 seconds**. Move your hand and release over the destination.

![A sustained index pinch moves a folder into a drop area.](demo/drag.gif)

</details>

<details>
<summary><strong>08 · Select multiple items</strong></summary>

In a file manager that supports drag selection, start on empty space. Hold an index pinch, drag a rectangle across the items, then release. This uses the same drag action as moving a file.

![A selection rectangle expands to cover four folders.](demo/select.gif)

</details>

### Design concepts

These two previews show possible future controls. The current app does **not** adjust volume or brightness.

<details>
<summary><strong>09 · Volume control · concept</strong></summary>

An example of how hand height could adjust the sound level in a dedicated audio mode.

![A simulated volume slider follows the height of an open palm.](demo/volume.gif)

</details>

<details>
<summary><strong>10 · Brightness control · concept</strong></summary>

An example of how moving an open palm could adjust display brightness in a dedicated display mode.

![A simulated brightness indicator changes with hand height.](demo/brightness.gif)

</details>

## Get started on Windows

Use Python 3.11 or 3.12 (64-bit), a webcam and a desktop session. Download the [project ZIP](https://github.com/kantamani67/AirPointer/archive/refs/heads/main.zip), extract it and open PowerShell in the folder containing `airpointer.py`.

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

## Project background

An independent implementation inspired by the interaction concept in [Gesture Controlled Virtual Mouse](https://github.com/Viral-Doshi/Gesture-Controlled-Virtual-Mouse). AirPointer has its own gesture logic, offline command set and tests.

[GitHub · @kantamani67](https://github.com/kantamani67)
