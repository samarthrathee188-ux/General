# Ant hill scene

The opening of video two, built from code in three.js. Nothing is downloaded or
licensed except three.js (MIT) and the Kokoro voice (Apache-2.0). The lofted
figure method follows `doorlessai/explainer-video` (MIT); the shapes are ours.

```bash
D=~/varnish/videos/02-diamond-hoax/ant-hill
python ant_hill_voice.py kokoro-v1.0.onnx voices-v1.0.bin $D   # vo.wav, timing.json, clip.png
node render.js ant-hill.html $D $D/st --stills 5,14,23,28.6    # look first
node render.js ant-hill.html $D $D/a.mp4 --from 0 --to 15      # then render, in parts
node render.js ant-hill.html $D $D/b.mp4 --from 15
python ant_hill_sound.py $D/timing.json $D/vo.wav $D/mix.wav
```

`npm i three@0.170.0 playwright` once, in this folder. `kit.js` holds the reusable
parts: the 1870s figure, the noise, the light and the gems.
