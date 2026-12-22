#!/bin/bash
cd "$(dirname "$0")/.."
blockMesh > log.blockMesh 2>&1 && snappyHexMesh -overwrite > log.snappyHexMesh 2>&1 \
 && topoSet > log.topoSet 2>&1 && createPatch -overwrite > log.createPatch 2>&1 && checkMesh > log.checkMesh 2>&1
echo "chain exit $?" > log.chain
