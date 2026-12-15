#!/usr/bin/env bash
# Run against a fresh headless host so saved furniture starts empty.
set -euo pipefail
cd "$(dirname "$0")/.."
shots=${1:-/tmp/low-tide-shots}
mkdir -p "$shots"
play() {
    sindri play run . --scene low-tide.scene --shots "$shots" --size 832x520 --steps "$1"
}
# Carry two individual crates home, build a planter, and leave the helm
# underway. This route uses actual walking and the starboard ramp.
play 'wait:0.25 shot:home hold:D wait:2.48 release:D key:E wait:0.1 expect:carried_kind=1 hold:A wait:1.25 release:A wait:0.2 expect:wood=1 hold:D wait:2.0 release:D key:E wait:0.2 expect:carried_kind=5 hold:A wait:3.12 release:A wait:0.2 expect:fibre=1 key:E wait:0.15 expect:building=1 shot:bench key:E wait:0.2 expect:garden=1 expect:crates=0 key:X wait:0.2 expect:building=0 shot:garden hold:D wait:0.38 release:D hold:W wait:1.05 release:W key:E wait:0.1 expect:at_helm=1 hold:W hold:A wait:1.2 release:A release:W shot:steering key:E hold:S wait:1 release:S expect:at_helm=0 expect:aboard=1 expect:speed>0.2 expect:growth>0.1 shot:underway'
