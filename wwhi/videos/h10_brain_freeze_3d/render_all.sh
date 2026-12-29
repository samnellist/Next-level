#!/bin/bash
# full render, resumable: two workers, each takes every other frame
cd "$(dirname "$0")"; P=/tmp/wwhi-venv/bin/python; N=$($P -c "from shots import END;print(int(round(END*30)))")
$P build.py --frames 0:$N --step 2 --pct 67 --spp 12 --threads 2 > /tmp/h10_a.log 2>&1 &
$P build.py --frames 1:$N --step 2 --pct 67 --spp 12 --threads 2 > /tmp/h10_b.log 2>&1 &
wait; echo "frames: $(ls ../../build/h10_brain_freeze_3d/frames | grep -vc part) of $N"
