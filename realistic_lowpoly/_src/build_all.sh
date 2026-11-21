#!/bin/bash
# Rebuild every realpoly pack (textures -> packs -> preview sheets). Low priority, 2 threads.
cd /workspace/assets_realpoly/_src
B=/home/box/apps/blender-4.2.3-linux-x64/blender
python3 make_tex.py
for p in characters interior props exterior; do
  nice -n 10 $B -b --factory-startup -t 2 -P $p.py > logs/$p.log 2>&1 || echo "FAIL $p"
  grep -iE "^Traceback|Error:" logs/$p.log | head -3
done
python3 compose.py characters "Characters (realpoly)" 4
python3 compose.py interior "Interior (realpoly)" 6
python3 compose.py props "Props (realpoly)" 6
python3 compose.py exterior "Exterior (realpoly)" 6
echo BUILD_DONE
