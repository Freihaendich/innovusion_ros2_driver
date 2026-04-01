#!/bin/bash

# Funktion zur Konfiguration der Kamera
configure_camera() {
    local device=$1
    local frame_rate=$2
    local sync_mode=$3

    echo "Konfiguriere $device..."
    	v4l2-ctl --device="$device" --set-ctrl frame_rate_control="$frame_rate"
    # NOTE: HDR=0 ==> 30 FPS MAX
    # NOTE: HDR=1 ==> 40 FPS
    # NOTE: HDR=2 ==> 60 FPS
    # Day (0), Night (1), Linear (2)
    v4l2-ctl --device="$device" --set-ctrl hdr=0                 # Linear (2) Mode (kein HDR)
    v4l2-ctl --device="$device" --set-ctrl frame_sync="$sync_mode"
    v4l2-ctl --device="$device" --set-ctrl horizontal_flip=1
    v4l2-ctl --device="$device" --set-ctrl vertical_flip=1
    v4l2-ctl --device="$device" --set-ctrl exposure_auto=1
    v4l2-ctl --device="$device" --set-ctrl trigger_mode=0
}

# Kamera 2 (Rechts oben) - 4K Streaming mit 16 FPS
configure_camera /dev/video0 16 0

# Kamera 3 (Rechts unten) - 4K Streaming mit 16 FPS
configure_camera /dev/video3 16 0

# Kamera 0 (Links oben) - Full HD Streaming mit 60 FPS
configure_camera /dev/video1 1/60 0

# Kamera 1 (Links unten) - Full HD Streaming mit 60 FPS
configure_camera /dev/video2 1/60 2
