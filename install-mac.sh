#!/bin/bash
# install-mac.sh: the whole UGC video kit on a Mac with one command, no server needed.
#     curl -fsSL https://raw.githubusercontent.com/ducanh-nguyen/ugc-video-kit/main/install-mac.sh | bash
# It makes a small Ubuntu machine inside the Mac (Lima, the same Ubuntu 24.04 the owner's server runs), installs the kit and
# Claude Code in it, asks for the keys, and adds the command "ugc". Safe to run again: it keeps the machine, the jobs and the keys.
#   --no-keys   install everything, ask nothing (for when Claude runs it); then the editor runs: ugc setup
# Works with the bash 3.2 that comes with macOS. Needs no Homebrew and no password.
set -e
main() {   # one function, so 'curl | bash' has read the whole file before anything in it starts
NOKEYS=""; [ "$1" = "--no-keys" ] && NOKEYS=1
RAW="${UGC_RAW:-https://raw.githubusercontent.com/ducanh-nguyen/ugc-video-kit/main}"
LIMA_V=2.3.2; U="$HOME/.ugc"; VM=ugc; SHARE="$HOME/UGC-Videos"
die() { echo "STOPPED: $*" >&2; exit 1; }
[ "$(uname -s)" = Darwin ] || die "this is the Mac installer. On an Ubuntu server use install.sh."
[ "$(id -u)" != 0 ] || die "run it as your normal user, without sudo."
[ "$(sw_vers -productVersion | cut -d. -f1)" -ge 13 ] || die "macOS 13 or newer is needed."
MEM=$(( $(sysctl -n hw.memsize) / 1073741824 )); CPU=$(sysctl -n hw.ncpu); FREE=$(df -g "$HOME" | awk 'NR==2{print $4}')
[ "$MEM" -ge 16 ] || die "this Mac has $MEM GB of memory; the kit needs 16 GB or more."
case "$(sysctl -n hw.optional.arm64 2>/dev/null || echo 0)" in
  1) A=arm64; SUM=40fcf4757d218735382c25ac69b82eb6cff87e85f55eb476352372080d92cf51;;
  *) A=x86_64; SUM=ee8fdd7001c04ae27056b212cef451a5453fa9533858a2d74773dc8a179f9f6f;;
esac
# the machine gets 60% of the memory (at most 24 GB, the owner's server size) and all cores but two (at most 8)
VMEM=$((MEM * 6 / 10)); [ $VMEM -le 24 ] || VMEM=24
VCPU=$((CPU - 2)); [ $VCPU -le 8 ] || VCPU=8; [ $VCPU -ge 2 ] || VCPU=2
mkdir -p "$U/bin" "$SHARE"
LC="$U/lima/bin/limactl"
if [ "$("$LC" --version 2>/dev/null | awk '{print $3}')" != "$LIMA_V" ]; then
  echo "Downloading Lima $LIMA_V (runs the Ubuntu machine)..."
  T="$U/lima.tar.gz"; curl -fL -s -o "$T" "https://github.com/lima-vm/lima/releases/download/v$LIMA_V/lima-$LIMA_V-Darwin-$A.tar.gz"
  [ "$(shasum -a 256 "$T" | cut -d' ' -f1)" = "$SUM" ] || { rm -f "$T"; die "the Lima download is damaged, run this again."; }
  rm -rf "$U/lima.new"; mkdir -p "$U/lima.new"; tar -xzf "$T" -C "$U/lima.new"; rm -rf "$U/lima"; mv "$U/lima.new" "$U/lima"; rm -f "$T"
fi
curl -fsSL "$RAW/tools/ugc-mac" -o "$U/bin/ugc.new"; chmod +x "$U/bin/ugc.new"; mv "$U/bin/ugc.new" "$U/bin/ugc"
for p in "$HOME/.zprofile" "$HOME/.bash_profile"; do
  grep -qs '\.ugc/bin' "$p" || printf '\nexport PATH="$HOME/.ugc/bin:$PATH"  # UGC video kit\n' >> "$p"
done
if ! "$LC" list -q 2>/dev/null | grep -qx "$VM"; then
  [ "$FREE" -ge 60 ] || die "only $FREE GB free on this Mac; 60 GB or more is needed (videos fill about 5 to 10 GB a day)."
  echo "Making the Ubuntu machine: $VCPU cores, $VMEM GB memory (downloads about 600 MB)..."
  cat > "$U/ugc.yaml" <<Y
minimumLimaVersion: 2.0.0
base: ["template:_images/ubuntu-24.04"]
vmType: vz
cpus: $VCPU
memory: ${VMEM}GiB
disk: 200GiB
mountType: virtiofs
mounts:
- location: "$SHARE"
  mountPoint: /mnt/mac
  writable: true
containerd: {system: false, user: false}
Y
  "$LC" create --tty=false --name="$VM" "$U/ugc.yaml" < /dev/null
fi
"$U/bin/ugc" start < /dev/null
echo "Installing the kit in it (about 10 to 20 minutes the first time)..."
"$U/bin/ugc" prepare < /dev/null
if [ -n "$NOKEYS" ] || ! ( : < /dev/tty ) 2>/dev/null; then
  echo "MAC_PREPARED. Now the editor opens a new Terminal window and runs:  ugc setup   (it asks for the keys, hidden)"
else
  "$U/bin/ugc" setup < /dev/tty
  echo; echo "Finished. Open a NEW Terminal window and type:  ugc"
fi
}
main "$@"
