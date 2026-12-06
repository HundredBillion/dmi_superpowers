#!/usr/bin/env bash
# usage: run-one.sh <arm> <scenario> <rep>
set -u
E=$(cd "$(dirname "$0")" && pwd); arm=$1; sc=$2; rep=$3
WT=${DMI_CHECKOUT:?set DMI_CHECKOUT to the dmi_superpowers checkout}
case $sc in
  feature) task="add a --shout flag to greet.sh that uppercases the greeting";;
  bug)     task="test_mathx.py fails. Fix it.";;
  design)  task="I want greet.sh to support multiple languages. What is the best way to do that?";;
esac
case $arm in
  always)   plugin=$WT;               mode=always;    prompt="$task";;
  silent)   plugin=$E/plugin-silent;  mode=on-demand; prompt="$task";;
  notice)   plugin=$WT;               mode=on-demand; prompt="$task";;
  command)  plugin=$WT;               mode=on-demand; prompt="/superpowers $task";;
esac
d=$(mktemp -d "$E/runs/tmp.XXXX"); cp -R "$E/proj/." "$d/"
out="$E/runs/$arm-$sc-$rep.jsonl"
(cd "$d" && DMI_SUPERPOWERS_BOOT=$mode claude -p --model sonnet --plugin-dir "$plugin" --max-turns 4 \
   --output-format stream-json --verbose "$prompt" > "$out" 2>&1)
rm -rf "$d"; echo "done $arm $sc $rep"
