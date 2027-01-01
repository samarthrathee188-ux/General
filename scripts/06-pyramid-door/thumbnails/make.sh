#!/bin/bash
# Makes the three pictures again from source/: grade, then words. The drawing itself: see source/README.txt
cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g); bash grade.sh
for f in a-gap b-noon c-pile d-door e-real; do node ../../../studio/packaging/lay.js $f.spec.json; done   # lay.js writes <out>.json beside the picture, so a spec may not have that name
