#!/usr/bin/env bash
# Checks that the Mac is ready to build videos. Run from the repo root:  ./scripts/doctor.sh
# Changes nothing. Prints PASS / FAIL per item and exits non-zero if anything required is missing.
set -uo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
fails=0
pass() { printf 'PASS  %s\n' "$*"; }
fail() { printf 'FAIL  %s\n' "$*"; fails=$((fails + 1)); }
info() { printf 'INFO  %s\n' "$*"; }

for cmd in git gh node npm uv ffmpeg ffprobe; do
  command -v "$cmd" >/dev/null 2>&1 && pass "$cmd $("$cmd" --version 2>&1 | head -1)" || fail "$cmd not found"
done

ffmpeg -hide_banner -encoders 2>/dev/null | grep -q libx264 && pass "ffmpeg has libx264" || fail "ffmpeg without libx264"
ffmpeg -hide_banner -filters 2>/dev/null | grep -q loudnorm && pass "ffmpeg has loudnorm" || fail "ffmpeg without loudnorm"

if [[ -x .venv/bin/python ]]; then
  pass "Python $(.venv/bin/python --version 2>&1)"
  for mod in mlx_whisper kokoro_onnx soundfile numpy scipy librosa pyloudnorm cv2 PIL regex jsonschema; do
    .venv/bin/python -c "import $mod" 2>/dev/null && pass "python: $mod" || fail "python: $mod missing"
  done
else
  fail ".venv missing (run scripts/setup-mac.sh)"
fi

for f in assets/models/kokoro-v1.0.onnx assets/models/voices-v1.0.bin; do
  [[ -s "$f" ]] && pass "$f" || fail "$f missing"
done
ls assets/fonts/ofl/notosansdevanagari/*.ttf >/dev/null 2>&1 && pass "Devanagari fonts" || fail "Devanagari fonts missing"
ls assets/geo/*_ind.zip >/dev/null 2>&1 && pass "India point-of-view borders" || fail "India point-of-view borders missing"

[[ -f engine/remotion/package.json ]] && pass "Remotion project exists" || info "Remotion project not created yet (first build session)"

mem_gb=$(( $(sysctl -n hw.memsize 2>/dev/null || echo 0) / 1073741824 ))
info "Memory: ${mem_gb} GB (start Remotion renders at --concurrency 4)"
info "Free disk: $(df -h . | awk 'NR==2 {print $4}')"

if (( fails > 0 )); then echo; echo "$fails check(s) failed."; exit 1; fi
echo; echo "All checks passed."
