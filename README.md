# Gesture Controlled Virtual Mouse

> [!TIP]
> **[Try Here — Open the AirPointer playground](https://airpointer-kantamani67.dressyjay16.chatgpt.site/)**
>
> We built a separate browser demo so you can try the virtual mouse without installing anything. Select **Start camera** and move your open palm to guide the cursor. Pinch your thumb and index finger briefly to like the postcard, then hold the pinch and drag it into the dashed box.
>
> You can also play with a mouse or touchscreen. The cursor stays inside the play area, and camera frames stay on your device.

| Start with the Alpine lake postcard | Change scenes and complete all five controls |
| :---: | :---: |
| [![AirPointer with the postcard, drop target and gesture guide](docs/airpointer/playground.jpg)](https://airpointer-kantamani67.dressyjay16.chatgpt.site/) | [![Afterglow postcard in the target with all five actions checked off](docs/airpointer/perfect-drop.jpg)](https://airpointer-kantamani67.dressyjay16.chatgpt.site/) |

> Gesture Controlled Virtual Mouse makes human computer interaction simple by making use of Hand Gestures and Voice Commands. The computer requires almost no direct contact. All i/o operations can be virtually controlled by using static and dynamic hand gestures along with a voice assistant. This project makes use of the state-of-art Machine Learning and Computer Vision algorithms to recognize hand gestures and voice commands, which works smoothly without any additional hardware requirements. It leverages models such as CNN implemented by [MediaPipe](https://github.com/google/mediapipe) running on top of pybind11. It consists of two modules: One which works direct on hands by making use of MediaPipe Hand detection, and other which makes use of Gloves of any uniform color. Currently it works on Windows platform.

**Current implementation** — This version uses a webcam for bare-hand tracking and an optional microphone for offline voice commands. It supports the mouse actions listed below. Glove tracking and general system I/O control are outside this version’s scope.

[Feature demos](#features) · [Windows setup](#get-started-on-windows) · [Gesture guide](#gesture-guide) · [Voice controls](#optional-offline-voice-controls)

## Features

- **Practice mode** shows the gestures the app detects without moving your desktop cursor.
- **Live mode** starts paused and releases a held drag if the camera loses track of your hand.
- **Local processing** keeps camera frames and microphone audio on your computer.

Click a dropdown to see the demo and instructions. **Reference only** marks features unavailable in this version.

[Watch the full video](https://www.youtube.com/watch?v=ufm6tfgo-OA) · [Hand gestures (0:40)](https://www.youtube.com/watch?v=ufm6tfgo-OA&t=40s) · [Voice assistant (3:00)](https://www.youtube.com/watch?v=ufm6tfgo-OA&t=180s)

The video, GIFs and screenshots show [Gesture Controller and Proton](https://github.com/xenon-19/Gesture_Controller), also featured in [Neuro-Cursor](https://github.com/Pardhiv-Chebrolu/Neuro-Cursor). The controls in this app differ from the recordings. Follow the instructions inside each dropdown.

### Gesture Recognition

<details>
<summary><strong>Neutral Gesture</strong> · Pause control</summary>

An open palm moves the pointer here. To hold it still, focus the preview and press **Space**, or say **pause** with voice enabled.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/palm.gif" alt="Reference demo — Palm" width="711">

</details>

<details>
<summary><strong>Move Cursor</strong></summary>

Move your open hand inside the outlined rectangle. The pointer follows the base of your middle finger.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/e20edfb1f368ffa600d96bd91031942ec97cb2ab/demo_media/move%20mouse.gif" alt="Reference demo — Move Cursor" width="711">

</details>

<details>
<summary><strong>Left Click</strong></summary>

Pinch your thumb and index finger together briefly, then release.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/left%20click.gif" alt="Reference demo — Left Click" width="711">

</details>

<details>
<summary><strong>Right Click</strong></summary>

Pinch your thumb and middle finger together briefly, then release.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/right%20click.gif" alt="Reference demo — Right Click" width="711">

</details>

<details>
<summary><strong>Double Click</strong> · Voice only</summary>

Enable [offline voice controls](#optional-offline-voice-controls), keep your hand open in view and say **double click**.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/double%20click.gif" alt="Reference demo — Double Click" width="711">

</details>

<details>
<summary><strong>Scrolling</strong></summary>

Pinch your thumb and ring finger together and move your hand up or down. This version supports vertical scrolling.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/Scrolling.gif" alt="Reference demo — Scrolling" width="711">

</details>

<details>
<summary><strong>Drag and Drop</strong></summary>

Hold the thumb–index pinch for 0.45 seconds. Move the item, then release the pinch to drop it.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/drag%20and%20drop.gif" alt="Reference demo — Drag and Drop" width="711">

</details>

<details>
<summary><strong>Multiple Item Selection</strong></summary>

In File Explorer, start a drag on empty space, draw a rectangle around the items and release.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/multiple%20item%20selection.gif" alt="Reference demo — Multiple Item Selection" width="711">

</details>

<details>
<summary><strong>Volume Control</strong> · Reference only</summary>

The clip shows how the reference controller adjusts system volume.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/Volume%20control.gif" alt="Reference demo — Volume Control" width="711">

</details>

<details>
<summary><strong>Brightness Control</strong> · Reference only</summary>

The clip shows how the reference controller changes display brightness.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/9be82cfc75aa4c04fff0e12dd4de853f9d83a101/demo_media/Brigntness%20Control.gif" alt="Reference demo — Brightness Control" width="711">

</details>

### Voice Assistant (Proton)

This app uses [Vosk](#optional-offline-voice-controls) for offline commands. Say the words in bold without a wake word. The screenshots show Proton’s commands for comparison.

<details>
<summary><strong>Launch / Stop Gesture Recognition</strong> · Session controls</summary>

Start the app with `--voice` and `--live`. Say **resume** to enable desktop control or **pause** to suspend it. Say **stop** to exit the app.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/4041eedc2f75fa2923902000b606a05a677629e8/demo_media/voice%20commands/proton%20launch%20stop%20gest.png" alt="Reference demo — launch stop gesture recognition" width="250">

</details>

<details>
<summary><strong>Google Search</strong> · Reference only</summary>

The screenshot shows Proton searching Google for GitHub.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/4041eedc2f75fa2923902000b606a05a677629e8/demo_media/voice%20commands/proton%20search.png" alt="Reference demo — proton search github" width="800">

</details>

<details>
<summary><strong>Find a Location on Google Maps</strong> · Reference only</summary>

Proton asks for a place name and opens the location in Google Maps.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/4041eedc2f75fa2923902000b606a05a677629e8/demo_media/voice%20commands/proton%20find%20location.png" alt="Reference demo — proton find location" width="800">

</details>

<details>
<summary><strong>File Navigation</strong> · Reference only</summary>

Proton lists files, opens a numbered entry and returns to the previous folder.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/4041eedc2f75fa2923902000b606a05a677629e8/demo_media/voice%20commands/proton%20list%20files.png" alt="Reference demo — proton list files" width="250">

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/4041eedc2f75fa2923902000b606a05a677629e8/demo_media/voice%20commands/proton%20open.png" alt="Reference demo — proton open" width="250">

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/4041eedc2f75fa2923902000b606a05a677629e8/demo_media/voice%20commands/proton%20go%20back.png" alt="Reference demo — proton go back" width="250">

</details>

<details>
<summary><strong>Current Date and Time</strong> · Reference only</summary>

Proton answers requests for the current date or time.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/d49c868acc41ac6c89489bfd80e5e5015a8cb571/demo_media/voice%20commands/proton%20date%20time.png" alt="Reference demo — proton date / time" width="250">

</details>

<details>
<summary><strong>Copy and Paste</strong> · Reference only</summary>

Proton copies the selection and pastes it at the cursor.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/4041eedc2f75fa2923902000b606a05a677629e8/demo_media/voice%20commands/proton%20copy.png" alt="Reference demo — proton copy" width="500">

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/4041eedc2f75fa2923902000b606a05a677629e8/demo_media/voice%20commands/proton%20paste.png" alt="Reference demo — proton paste" width="500">

</details>

<details>
<summary><strong>Sleep / Wake up Proton</strong> · Pause and resume</summary>

Say **pause** to suspend pointer actions and **resume** to continue. The microphone stays active while paused.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/4041eedc2f75fa2923902000b606a05a677629e8/demo_media/voice%20commands/proton%20bye%20wake%20up.png" alt="Reference demo — proton sleep / wake up" width="250">

</details>

<details>
<summary><strong>Exit</strong> · Stop command</summary>

Say **stop** with voice enabled, or focus the preview and press **Q** or **Esc**.

<img src="https://raw.githubusercontent.com/xenon-19/Gesture_Controller/4041eedc2f75fa2923902000b606a05a677629e8/demo_media/voice%20commands/proton%20exit.png" alt="Reference demo — proton exit" width="250">

</details>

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
