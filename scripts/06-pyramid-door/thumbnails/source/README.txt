How the three drawings were made (our own 3D scenes, no photograph, no outside picture).
1. Copy scripts/06-pyramid-door/film (sets) and studio/scene3d/film to a work folder. Never patch the repository's own copy while a film is drawn.
2. In the copy: patch -p1 < scenes.patch   (camera, light, who is in the picture). matte.patch on top of that gives noon-matte.png.
3. python mk.py <data> 4 61 152   writes timing.json without captions or titles (recording v7).
4. nice -n 10 node film/render.js <data> out --stills 16.9,343.72,972.84 --rw 1920 --w 1920 --sets <copy of sets> --threeDir studio/scene3d/node_modules/three
   16.9 = pile.jpg, 343.72 = noon.jpg, 972.84 = gap.jpg
5. bash ../make.sh   grades them and sets the words.
d-door (1 January 2027): shot 5 at 19.5 s, drawn with captions, plates and labels taken out of timing.json, = door.jpg; python dusk.py door.jpg door-g.jpg makes the dusk.
e-real (1 January 2027): python teynard.py <the LOC tif, 3c27802u.tif> real-g.jpg : crop, tone and light on a real photograph; the dark left side is where the photograph ends.
