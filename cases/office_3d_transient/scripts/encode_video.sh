#!/bin/bash
# PNG frames -> WebM (website) and AVI/Motion-JPEG (upload). 10 fps = 2x real time.
cd "$(dirname "$0")/../../images/video" || exit 1
SRC="multifilesrc location=frames/f_%04d.png index=0 caps=image/png,framerate=10/1 ! pngdec ! videoconvert"
gst-launch-1.0 -q $SRC ! vp8enc target-bitrate=8000000 deadline=1000000 cpu-used=1 threads=6 ! webmmux ! filesink location=office_airflow.webm
gst-launch-1.0 -q $SRC ! jpegenc quality=93 ! avimux ! filesink location=office_airflow.avi
