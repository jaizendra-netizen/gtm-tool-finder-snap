# gtm-tool-finder (snap)

A small command-line client, packaged as a snap, for the free, read-only
[GTM Tool Finder API](https://gtm-tool-finder-api.jaizendra.workers.dev), which serves the public
[OneGTMLab GTM tool directory](https://www.onegtmlab.dev/tool-directory): API reviews of sales and marketing tools,
head-to-head comparisons and plain-English glossary terms. No API key, no sign-up. Python 3 standard library only.

## Install

```bash
sudo snap install gtm-tool-finder --edge
```

## Use

```bash
gtm-tool-finder apollo
gtm-tool-finder --kind comparison --limit 5 clay
gtm-tool-finder --categories
gtm-tool-finder --get attio --json
```

Exit codes: 0 results, 1 no results, 2 error.

## Test and build

```bash
python3 -m unittest discover -s tests -v   # the live tests need an internet connection
./build-snap.sh                            # packs gtm-tool-finder_1.0.0_all.snap (needs squashfs-tools)
```

`snap/snapcraft.yaml` is the equivalent snapcraft recipe; `build-snap.sh` packs the same content with plain `mksquashfs`
so it also works on macOS without a build VM.

Built by [OneGTMLab](https://www.onegtmlab.dev), a GTM engineering agency. MIT licensed.
