#!/usr/bin/env bash
# One-time setup on an Apple Silicon Mac. Run from the repo root:  ./scripts/setup-mac.sh
# Safe to re-run: every step skips what is already there.
# Downloads: Homebrew packages, Python packages, OFL fonts, Kokoro model files, Natural Earth data.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
say() { printf '\n== %s\n' "$*"; }
warn() { printf '!! %s\n' "$*" >&2; }

say "Checking the machine"
[[ "$(uname -s)" == "Darwin" ]] || { warn "This script is for macOS."; exit 1; }
[[ "$(uname -m)" == "arm64" ]] || warn "Not Apple Silicon: mlx-whisper won't run; use faster-whisper instead."
xcode-select -p >/dev/null 2>&1 || { warn "Run 'xcode-select --install' first, then re-run this script."; exit 1; }
command -v brew >/dev/null 2>&1 || { warn "Install Homebrew from https://brew.sh first, then re-run this script."; exit 1; }

say "Homebrew packages (git, gh, node, uv, ffmpeg)"
brew bundle --file "$ROOT/scripts/Brewfile"

say "Python 3.12 virtual environment in .venv"
[[ -d .venv ]] || uv venv .venv --python 3.12
uv pip install --python .venv/bin/python -r engine/tools/requirements.txt

say "Fonts (OFL, from the google/fonts repository) -> assets/fonts"
FONTS=(
  ofl/notosansdevanagari ofl/notoserifdevanagari ofl/mukta ofl/hind ofl/baloo2
  ofl/tirodevanagarihindi ofl/kalam ofl/teko ofl/khand ofl/rozhaone ofl/yatraone
  ofl/inter ofl/nunito ofl/anton ofl/librecaslontext ofl/permanentmarker apache/specialelite
)
if [[ ! -d assets/fonts/.git ]]; then
  mkdir -p assets
  git clone --depth 1 --filter=blob:none --sparse https://github.com/google/fonts.git assets/fonts
fi
git -C assets/fonts sparse-checkout set "${FONTS[@]}"

say "Kokoro model files -> assets/models"
mkdir -p assets/models
KOKORO=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [[ -s "assets/models/$f" ]] || curl -fL --retry 2 -o "assets/models/$f" "$KOKORO/$f" || warn "Could not download $f; check the kokoro-onnx releases page."
done

say "Natural Earth data -> assets/geo (India point-of-view borders)"
mkdir -p assets/geo
NE=https://naciscdn.org/naturalearth
for f in 10m/cultural/ne_10m_admin_0_countries_ind.zip 10m/cultural/ne_10m_admin_1_states_provinces.zip 50m/physical/ne_50m_land.zip; do
  out="assets/geo/$(basename "$f")"
  [[ -s "$out" ]] || curl -fL --retry 2 -o "$out" "$NE/$f" || warn "Could not download $f; check naturalearthdata.com for the current file name."
done

say "Done"
echo "Whisper models download on first use (mlx-community/whisper-large-v3-turbo)."
echo "The Remotion project is created in engine/remotion in the first build session (see engine/remotion/README.md)."
echo "Next: ./scripts/doctor.sh"
