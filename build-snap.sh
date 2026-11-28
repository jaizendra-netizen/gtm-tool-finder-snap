#!/bin/sh
# Pack the snap without snapcraft/LXD (works on macOS or Linux; needs squashfs-tools).
# Produces gtm-tool-finder_1.0.0_all.snap with the same content snap/snapcraft.yaml describes.
set -eu
cd "$(dirname "$0")"
rm -rf .snapbuild && mkdir -p .snapbuild/meta/gui .snapbuild/bin
cp bin/gtm-tool-finder .snapbuild/bin/gtm-tool-finder
chmod 755 .snapbuild/bin/gtm-tool-finder
cp snap/gui/icon.png .snapbuild/meta/gui/icon.png
cat > .snapbuild/meta/snap.yaml <<'Y'
name: gtm-tool-finder
version: '1.0.0'
summary: Search the OneGTMLab GTM tool directory from the command line
description: |
  gtm-tool-finder is a small command-line client for the free, read-only GTM Tool Finder API.
  It searches the public OneGTMLab GTM tool directory: API reviews of sales and marketing tools,
  head-to-head comparisons and plain-English glossary terms. No API key and no sign-up.
  Usage: gtm-tool-finder apollo | gtm-tool-finder --kind comparison clay | gtm-tool-finder --categories
architectures: [all]
base: core22
confinement: strict
grade: stable
license: MIT
links:
  contact:
    - https://www.onegtmlab.dev/tool-directory
  website:
    - https://www.onegtmlab.dev/tool-directory
  source-code:
    - https://github.com/jaizendra-netizen/gtm-tool-finder-snap
  issues:
    - https://github.com/jaizendra-netizen/gtm-tool-finder-snap/issues
apps:
  gtm-tool-finder:
    command: bin/gtm-tool-finder
    plugs: [network]
Y
mksquashfs .snapbuild gtm-tool-finder_1.0.0_all.snap -noappend -comp xz -no-xattrs -no-fragments -all-root >/dev/null
ls -l gtm-tool-finder_1.0.0_all.snap
