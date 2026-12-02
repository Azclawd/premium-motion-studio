#!/usr/bin/env bash
# Premium Motion Studio — dependency check and installer.
#
#   bash install_deps.sh --check      report what is installed / missing (changes nothing)
#   bash install_deps.sh              install everything missing (asks before each download)
#   bash install_deps.sh --yes        install without prompting (CI / already approved)
#   bash install_deps.sh --no-skills  skip the companion Claude skills
#
# Installs:
#   1. ffmpeg + ffprobe (Homebrew on macOS, apt on Debian/Ubuntu) — encoding, QA gate, sharpen
#   2. Node.js (for Remotion builds) — via Homebrew/apt if missing
#   3. Real-ESRGAN ncnn-vulkan (xinntao/Real-ESRGAN v0.2.5.0, ~50 MB) — AI upscaling
#   4. RIFE ncnn-vulkan (nihui/rife-ncnn-vulkan 20221029, ~440 MB) — frame interpolation to 60 fps
#   5. Companion Claude skills (optional): remotion-dev/skills, elevenlabs/skills
# AI tools go to $AI_TOOLS (default ~/.premium-motion-studio/aitools) as esrgan/ and rife/.
set -euo pipefail

MODE=install; YES=0; SKILLS=1
for a in "$@"; do
  case "$a" in
    --check) MODE=check ;;
    --yes|-y) YES=1 ;;
    --no-skills) SKILLS=0 ;;
  esac
done

AI_TOOLS="${AI_TOOLS:-$HOME/.premium-motion-studio/aitools}"
OS="$(uname -s)"
case "$OS" in
  Darwin) PLAT=macos ;;
  Linux) PLAT=ubuntu ;;
  *) echo "Unsupported OS: $OS (install ffmpeg, node, Real-ESRGAN and RIFE manually)"; exit 1 ;;
esac
ESRGAN_URL="https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesrgan-ncnn-vulkan-20220424-${PLAT}.zip"
RIFE_URL="https://github.com/nihui/rife-ncnn-vulkan/releases/download/20221029/rife-ncnn-vulkan-20221029-${PLAT}.zip"

ok()   { printf "  \033[32mok\033[0m    %s\n" "$1"; }
miss() { printf "  \033[31mmiss\033[0m  %s\n" "$1"; MISSING=1; }
ask()  { [ "$YES" = 1 ] && return 0; read -r -p "  $1 [y/N] " r; [[ "$r" =~ ^[Yy]$ ]]; }
MISSING=0

have_ffmpeg() { command -v ffmpeg >/dev/null && command -v ffprobe >/dev/null && [[ "$(ffmpeg -hide_banner -filters 2>/dev/null)" == *blurdetect* ]]; }
have_esrgan() { [ -x "$AI_TOOLS/esrgan/realesrgan-ncnn-vulkan" ] && [ -d "$AI_TOOLS/esrgan/models" ]; }
have_rife()   { ls "$AI_TOOLS"/rife/*/rife-ncnn-vulkan >/dev/null 2>&1; }

check() {
  echo "Premium Motion Studio — dependencies"
  have_ffmpeg && ok "ffmpeg/ffprobe with blurdetect ($(ffmpeg -version | head -1 | cut -d' ' -f3))" || miss "ffmpeg/ffprobe with blurdetect (ffmpeg 6+)"
  command -v node >/dev/null && ok "node $(node -v)" || miss "node (needed for Remotion builds)"
  command -v python3 >/dev/null && ok "python3 $(python3 -V | cut -d' ' -f2)" || miss "python3"
  have_esrgan && ok "Real-ESRGAN in $AI_TOOLS/esrgan" || miss "Real-ESRGAN ncnn-vulkan ($AI_TOOLS/esrgan)"
  have_rife && ok "RIFE in $AI_TOOLS/rife" || miss "RIFE ncnn-vulkan ($AI_TOOLS/rife)"
  [ -n "${ELEVENLABS_API_KEY:-}" ] && ok "ELEVENLABS_API_KEY set" || echo "  info  ELEVENLABS_API_KEY not set in this shell (needed for gen_vo.py / check_vo.py; load it from your project's env file)"
  for s in remotion-best-practices text-to-speech speech-to-text sound-effects; do
    if [ -d "$HOME/.claude/skills/$s" ] || [ -d "./.claude/skills/$s" ]; then ok "skill: $s"; else echo "  opt   skill: $s (companion, optional)"; fi
  done
}

fetch_zip() { # url dest_dir
  local tmp; tmp="$(mktemp -d)"
  echo "  downloading $1"
  curl -fL --retry 3 -o "$tmp/pkg.zip" "$1"
  mkdir -p "$2"; unzip -q -o "$tmp/pkg.zip" -d "$2"; rm -rf "$tmp"
}

install() {
  check || true
  [ "$MISSING" = 0 ] && { echo "All required dependencies present."; }

  if ! have_ffmpeg; then
    if [ "$PLAT" = macos ] && command -v brew >/dev/null; then
      ask "Install ffmpeg with Homebrew (brew install ffmpeg)?" && brew install ffmpeg
    elif command -v apt-get >/dev/null; then
      ask "Install ffmpeg with apt (sudo apt-get install -y ffmpeg)?" && sudo apt-get install -y ffmpeg
    else echo "  install ffmpeg 6+ manually: https://ffmpeg.org/download.html"; fi
  fi
  if ! command -v node >/dev/null; then
    if [ "$PLAT" = macos ] && command -v brew >/dev/null; then ask "Install Node.js with Homebrew?" && brew install node
    elif command -v apt-get >/dev/null; then ask "Install Node.js with apt?" && sudo apt-get install -y nodejs npm
    else echo "  install Node.js 18+ manually: https://nodejs.org"; fi
  fi
  if ! have_esrgan; then
    if ask "Download Real-ESRGAN ncnn-vulkan (~50 MB) from github.com/xinntao/Real-ESRGAN into $AI_TOOLS/esrgan?"; then
      fetch_zip "$ESRGAN_URL" "$AI_TOOLS/esrgan"
      # some archives nest one folder deep: flatten it
      inner="$(find "$AI_TOOLS/esrgan" -maxdepth 2 -name realesrgan-ncnn-vulkan -type f | head -1)"
      [ -n "$inner" ] && [ "$(dirname "$inner")" != "$AI_TOOLS/esrgan" ] && cp -R "$(dirname "$inner")"/. "$AI_TOOLS/esrgan/"
      chmod +x "$AI_TOOLS/esrgan/realesrgan-ncnn-vulkan"
    fi
  fi
  if ! have_rife; then
    if ask "Download RIFE ncnn-vulkan (~440 MB) from github.com/nihui/rife-ncnn-vulkan into $AI_TOOLS/rife?"; then
      fetch_zip "$RIFE_URL" "$AI_TOOLS/rife"
      chmod +x "$AI_TOOLS"/rife/*/rife-ncnn-vulkan
    fi
  fi
  if [ "$PLAT" = macos ] && [ -d "$AI_TOOLS" ]; then xattr -dr com.apple.quarantine "$AI_TOOLS" 2>/dev/null || true; fi

  if [ "$SKILLS" = 1 ] && command -v npx >/dev/null; then
    for repo in remotion-dev/skills elevenlabs/skills; do
      ask "Install companion Claude skills from $repo (npx skills add $repo)?" && npx -y skills add "$repo" || true
    done
  fi
  echo; MISSING=0; check
}

if [ "$MODE" = check ]; then check; exit $MISSING; else install; fi
