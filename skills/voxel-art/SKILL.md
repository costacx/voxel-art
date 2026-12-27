---
name: voxel-art
description: >-
  Builds voxel animations and videos in code with three.js: floating islands, buildings, characters and words made of
  thousands of small cubes that arrive, break, get eaten and regroup, with corner shadows, day and night, exported as MP4
  (vertical 9:16 or any size). Use when something should look like voxels, cubes or a blocky 3D world, or when the user
  asks for a Minecraft style (it makes an original world, never the characters or textures of the game). Not for flat
  pixel art, low poly triangles, or toy bricks.
license: MIT
metadata:
  author: Ricardo Xalma (CostaCX)
  version: "1.0.0"
---

# Voxel Art

A voxel world has **one rule: everything is cubes of the same size**. The fun is that they can be counted, moved and eaten. `assets/vox.js` has the grid and the cubes, `assets/stage.js` the sky, the sun and the camera, and `assets/scene.js` a finished example.

Answer, and write the lettering, in the user's language.

## The seven rules

1. **One size of cube** for all that touches the ground. Words in the sky can be smaller.
2. **An island, not a floor.** A world with edges looks like a toy, and you can see its earth and its stone.
3. **Three tones for each material,** very near each other. One flat colour looks like plastic.
4. **Few cubes for a face.** Two eyes of nine cubes say more than fifty.
5. **Big, middle and small:** a mountain, a tree, a flower.
6. **Things obey the grid** when they rest. Only what moves can turn.
7. **Original characters.** For "like that game", make a new world, and use none of its creatures, tools, textures or names.

## Steps

1. **Choose one island** and what happens to its cubes: they arrive, go away, or change.
2. **Copy** `assets/` to a working folder. Rewrite `scene.js` for the user's subject: it is a CostaCX example, so change the character, the words and the signature.
3. **Fill one `grid`** with the land. Give each cube its second in `at`: distance from the centre is the easiest wave.
4. **Make characters** with one small grid for each part, inside a `group`.
5. **Write `act(t, studio)`:** groups, lamps, `studio.night` and `studio.shot`.
6. **Contact sheet:** `python3 scripts/capture.py FOLDER sheet 1 3 5`. Look at one frame at full size too: `sheet 3 --size 1080x1920 --stills`.
7. **Video:** `python3 scripts/capture.py FOLDER video` writes `video.mp4` with sound. Watch it before delivering it.

`MANUAL.md` has every tool, a worked example and ready-made prompts. `examples/rocket.js` is that example, ready to copy over `assets/scene.js`.

## How it moves

- **Waves.** A cube never arrives alone, and never at the same time as all the others.
- **Characters hop.** Two frames up, two down, and a small flat moment on the ground.
- **Arms turn from the shoulder** in one piece. There are no elbows.
- **What is eaten goes to the mouth,** and the hole stays.
- **The camera goes round slowly,** 20 or 30 degrees in all the video.

## Before rendering

- [ ] You can count the cubes of an eye.
- [ ] The robot or the animal is not the same colour as what is behind it.
- [ ] There is a dark side and a light side in each cube.
- [ ] No cube hangs in the air without a reason.
- [ ] For vertical social video: the words are in the upper third, and nothing important touches the edges.

## Do not

- Use the characters, textures, logo or font of a video game.
- Mix cubes of many sizes in the same world.
- Put textures on the cubes. Their colour is enough.
- Leave "COSTACX", its robot or its website in someone else's video.

## Requirements

`pip install -r scripts/requirements.txt`, Chrome or Chromium, and ffmpeg. The font is included, so it works offline. It has the letters of the western European languages.
