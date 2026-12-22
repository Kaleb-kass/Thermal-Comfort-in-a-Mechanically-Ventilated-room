#!/bin/bash
# Stage 1: 0 -> 120 s, frame every 2 s (log.run)
# Stage 2: 120 -> 135 s, frame every 0.2 s for a smooth video (log.video)
# Safe to re-run: a finished stage 1 is skipped, an existing log.video is never overwritten.
cd "$(dirname "$0")/.." || exit 1
pgrep -x mpirun > /dev/null && { echo "another mpirun job is running"; exit 1; }
[ -e log.video ] && { echo "log.video exists - move it aside before repeating the video stage"; exit 1; }

if ! grep -q "^End" log.run 2>/dev/null; then
    [ -e log.run ] && { echo "log.run exists but is unfinished - check it first"; exit 1; }
    echo "$(date '+%T') stage 1: 0-120 s"
    mpirun -np 6 buoyantPimpleFoam -parallel > log.run 2>&1
    grep -q "^End" log.run || { echo "stage 1 failed - see log.run"; exit 1; }
fi
[ -d processor0/120 ] || { echo "no saved state at 120 s - stopping"; exit 1; }
free_gb=$(df --output=avail -BG . | tail -1 | tr -dc '0-9')
[ "$free_gb" -ge 7 ] || { echo "only ${free_gb} GB free, need about 7 for the video frames"; exit 1; }

cp system/controlDict system/controlDict.stage1
trap 'cp system/controlDict.stage1 system/controlDict' EXIT      # always restore stage-1 settings
sed -i 's/startFrom startTime;/startFrom latestTime;/; s/endTime 120;/endTime 135;/; s/writeInterval 2;/writeInterval 0.2;/' system/controlDict
echo "$(date '+%T') stage 2: 120-135 s, every 0.2 s"
mpirun -np 6 buoyantPimpleFoam -parallel > log.video 2>&1
grep -q "^End" log.video && echo "$(date '+%T') done" || { echo "stage 2 failed - see log.video"; exit 1; }
