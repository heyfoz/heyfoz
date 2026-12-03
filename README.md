# Forrest Moulin

I build Gestique, a tool for practicing American Sign Language. I animate signs for learners to follow and use hand tracking to give them feedback when they try a sign themselves. I also build tools that process documents and audio on your own device.

[Try a Gestique lesson](https://gestique.io/coach) · [Read the engineering notes](https://forrestmoulin.com/?project=gestique) · [LinkedIn](https://www.linkedin.com/in/moulinf/)

<details>
<summary>See the “Say hello” lesson</summary>

<a href="https://gestique.io/coach"><img src="https://forrestmoulin.com/assets/gestique.webp" width="340" alt="Gestique’s Say hello lesson with a signing avatar, replay controls, and a button to mark the sign as practiced."></a>

</details>

## Code you can try

**Browser hand tracking.** My MediaPipe examples run landmark detection in the browser. The combined hand and face example shows how each video frame becomes coordinates you can draw and use for gesture feedback. [Read the JavaScript](https://github.com/heyfoz/nodejs-mediapipe/blob/main/public/js/hand_face_detection.js) · [Run the examples](https://github.com/heyfoz/nodejs-mediapipe#setup-instructions)

**PDF forms and OCR.** I built a browser tool for merging PDFs and reading scanned pages. One tricky case is merging two filled forms that both use a field called `name`. The test creates two different answers, saves the merged PDF, and reopens it to verify that both answers survived. [Open the PDF tool](https://heyfoz.github.io/parse-pdf/) · [Read the regression test](https://github.com/heyfoz/parse-pdf/blob/0242156cf801cbac2869628cc28182a5dba11a73/tests/web.test.mjs#L37-L64)

**Local audio captions.** My Python tool turns a recording into a transcript or timed subtitles on a CPU. Once the Whisper model is cached, you can disconnect and export an SRT or WebVTT file. [Run the offline example](https://github.com/heyfoz/python-openai-whisper#download-a-model-for-offline-use)
