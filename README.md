# khipu-playground (GitHub backing repo: WIRED)

Operational GitHub-side source mirror of the Hugging Face Space [SZLHOLDINGS/khipu-playground](https://huggingface.co/spaces/SZLHOLDINGS/khipu-playground), wired by the estate wiring lap on 2026-12-08. This repo carries the Space frontend, backend and Dockerfile so the app builds and runs from GitHub, aligned with the live Space.

## Scope and data boundary

The demo builds a hash-chained receipt from a typed claim entirely in the browser using SHA-256 (WebCrypto). Nothing is sent to a server and nothing is signed. Whether the demo is non-clinical or has patient-data, PHI, or synthetic-only restrictions is UNKNOWN.

## Run it

- ```bash
docker build -t khipu-playground . && docker run -p 7860:7860 khipu-playground
## What this is NOT

- It is a research demo, not a product, and the page does not run a Khipu model.
- The Khipu model family is not qualified for release; the recorded 2/6 abstention result remains a release blocker and `publication_eligible` is false.
- A receipt proves only that the bytes were hashed in that order in that tab; it does not establish whether the claim is true.
- The measured 2026-11-14 status used shared `cpu-basic` hardware, with no GPU or performance claims.
- The Space card describes function and measured status; it is not itself a receipt.

```
- Live instance: https://huggingface.co/spaces/SZLHOLDINGS/khipu-playground

## Alignment facts

- Text files mirrored from the Space tree: 10
- Skipped (binary or >256KB): Dockerfile. Binaries remain on the Space; nothing was fabricated to fill them.
- Alignment receipt: SZLHOLDINGS/wave-logs mesh/2026-12-08/ouroboros/github-wiring-lap/

## Original backing README (verbatim, preserved)

> # khipu-playground
> Backing repo for HF Space SZLHOLDINGS/khipu-playground (szl-holdings estate alignment, LAP133 fire)

## Space card (from the Space README)

---
title: Khipu — the receipt playground
sdk: docker
pinned: false
license: apache-2.0
---

<!-- SZL-ESTATE-CARD:v2:START -->
<p align="center"><a href="https://a-11-oy.com/"><img src="https://huggingface.co/spaces/SZLHOLDINGS/README/resolve/main/assets/estate-banner-v2.svg" alt="SZL Holdings — governed, receipted, verifiable" width="100%"></a></p>

**Control before action. Evidence after.**

[Product](https://a-11-oy.com) · [Proof](https://a11oy.net) · [GitHub](https://github.com/szl-holdings) · [HF org](https://huggingface.co/SZLHOLDINGS)
<!-- SZL-ESTATE-CARD:v2:END -->

# Khipu — receipt playground (research demo)
<!-- HOLO3D:v1 -->
## SZL Holo-Stats 3D

![SZL Holo-Stats 3D](assets/holo_stats_3d.svg)

*Live hub metrics, isometric holo render, geometrically non-overlapping, 2026-11-26T23:34Z. Receipts: SZLHOLDINGS/wave-logs mesh/2026-11-26/ouroboros/holo3d-cards/*

<p align="center"><img src="https://huggingface.co/spaces/SZLHOLDINGS/khipu-playground/resolve/main/holo/banner.svg" alt="SZL Holo Banner"></p>


**Research demo, not a product.** The Khipu model family is not qualified for release:
the recorded 2/6 abstention result remains a release blocker and `publication_eligible`
is false. This page does not run a Khipu model.

Type a claim and see how a hash-chained khipu receipt is built, entirely in your
browser with SHA-256 (WebCrypto). Nothing is sent to a server and nothing is signed.
The receipt proves only that these bytes were hashed in this order in this tab;
it says nothing about whether the claim is true.

Khipu-family model repos showed about 6,600 downloads in the Hub's 30-day
counter on 2026-11-12. Download counts are not users or usage. Khipu models remain
unpromoted; see each model card for its evaluation status.

---

## Status — measured live 2026-11-14

**RUNNING** on `cpu-basic` shared hardware · **Live:** <https://szlholdings-khipu-playground.hf.space> · deployed revision [`2364f3ddbc`](https://huggingface.co/spaces/SZLHOLDINGS/khipu-playground/tree/main)

## Estate provenance

🜂 **SZL Holdings estate artifact** — *the estate that receipts its own thinking.*

- Front door: <https://a-11-oy.com> · org: <https://huggingface.co/SZLHOLDINGS> · source: <https://github.com/szl-holdings>
- Doctrine v11 · Λ = Conjecture 1 (advisory) · estate honesty bus: <https://a-11-oy.com/api/a11oy/healthz>

## Honest limitations

- Shared `cpu-basic` hardware. No GPU or performance claims.
- This card describes function and measured status only — it is not itself a receipt. Verified estate receipts live on the tamper-evident chain and public datasets, not on this page.


---

## SZL estate showcase card

# khipu playground

A receipt-bearing dataset of the [SZL Holdings](https://huggingface.co/SZLHOLDINGS) estate: every artifact family carries its dated audit and source links.

- **Repo:** [SZLHOLDINGS/khipu-playground](https://huggingface.co/spaces/SZLHOLDINGS/khipu-playground)
- **Canonical source:** https://github.com/szl-holdings (org)

<p><img src="assets/szl-card/mesh-receipts.svg" alt="Receipt families" width="720" /></p>

<!-- szl:showcase-card v1 generated 2026-11-20T06:23:36Z by szl-holdings/estate-cards weaver v0.1.0 -->

<sub>Generated by the [estate-cards weaver](https://github.com/szl-holdings/estate-cards) (stdlib Python, deterministic SVG, KANCHAY palette). Numbers labeled MEASURED/REPORTED/UNKNOWN with capture time 2026-11-20T06:23:36Z UTC; verify at source. Card id 5e0a4ca127dd1272.</sub>
