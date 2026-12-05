# Thin wrapper around the official, unmodified PrintGuard CPU image.
# Pinned by tag and multi-arch index digest (amd64 + arm64); Renovate updates both.
# Upstream already provides Python, the models, the dashboard and MediaMTX, plus
# WORKDIR /app and the MODEL_DIR / STATIC_DIR / MEDIAMTX_* environment.
FROM ghcr.io/oliverbravery/printguard:3.1.0@sha256:7bf0cf79cdd26b3c99f4b34495a42484859d4c1ed7a69129eee38f503423c9a1

COPY run.py /run.py

# Upstream CMD is ["printguard"]; run.py configures the environment from the
# app options and then execs it, so signals reach PrintGuard directly.
CMD ["python3", "-I", "/run.py"]

ARG BUILD_VERSION
ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_REF

# Upstream PrintGuard is GPL-2.0-only; the bundled Light/Standard model weights are
# AGPL-3.0-only with a self-hosting exception (see /app/models/LICENSE.md and
# /app/THIRD_PARTY_NOTICES.md, kept unchanged). The wrapper files are MIT.
LABEL \
  io.hass.version=${BUILD_VERSION} \
  io.hass.type="addon" \
  io.hass.arch="${BUILD_ARCH}" \
  org.opencontainers.image.licenses="GPL-2.0-only AND AGPL-3.0-only AND MIT" \
  org.opencontainers.image.title="PrintGuard Home Assistant app" \
  org.opencontainers.image.description="Local AI-powered 3D print failure detection" \
  org.opencontainers.image.created=${BUILD_DATE} \
  org.opencontainers.image.revision=${BUILD_REF} \
  org.opencontainers.image.version=${BUILD_VERSION}
