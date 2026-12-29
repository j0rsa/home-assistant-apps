# Multi-stage build: extract application from upstream image
ARG UPSTREAM_IMAGE=ghcr.io/raylabshq/gitea-mirror:v3.102.0
# Use HA Ubuntu base image with bashio (BUILD_FROM comes from build.yaml)
ARG BUILD_FROM=ghcr.io/home-assistant/base-ubuntu:26.04

FROM ${UPSTREAM_IMAGE} AS upstream

FROM ${BUILD_FROM}

ARG BUILD_VERSION
ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_REF

# Copy application files from upstream image
COPY --from=upstream /app /app
# Try to copy gitea-mirror binary if it exists (may be in different locations)
RUN if [ -f /app/docker-entrypoint.sh ]; then chmod +x /app/docker-entrypoint.sh; fi || true

# Bun from the upstream image rather than the latest from bun.sh: since v3.88.0 the server
# is compiled with `bun compile` (dist/server.aot), which only runs on the exact Bun build
# that compiled it. Older images (v3.87.0 and before) carry their Bun there as well.
COPY --from=upstream /usr/local/bin/bun /usr/local/bin/bun

# curl stays: bashio needs it to talk to the Supervisor API
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    curl \
    ca-certificates \
    jq \
    netcat-openbsd && \
    ln -sf bun /usr/local/bin/bunx && \
    bun --version && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/* /tmp/*

# Ensure PATH includes /usr/local/bin where bun is installed
# This ensures PATH is available to all processes, including exec'd scripts
ENV PATH="/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"

# Copy run script. Smoke test: fail the build if bun or the server the upstream
# entrypoint runs is missing: the compiled dist/server.aot (v3.88.0+) or, in older
# images, dist/server/entry.mjs with its node_modules.
COPY run.sh /app/ha-run.sh
RUN chmod +x /app/ha-run.sh && \
    bun --version && \
    test -x /app/docker-entrypoint.sh && \
    if [ -f /app/dist/server.aot ]; then \
        echo "server: compiled (dist/server.aot)"; \
    else \
        test -f /app/dist/server/entry.mjs && test -d /app/node_modules && \
        echo "server: dist/server/entry.mjs"; \
    fi

WORKDIR /app

CMD ["/app/ha-run.sh"]

LABEL \
  io.hass.version=${BUILD_VERSION} \
  io.hass.type="addon" \
  io.hass.arch="${BUILD_ARCH}" \
  org.opencontainers.image.licenses="AGPL-3.0" \
  org.opencontainers.image.title="Gitea Mirror Home Assistant add-on" \
  org.opencontainers.image.description="Mirror GitHub repositories into Gitea via Home Assistant" \
  org.opencontainers.image.created=${BUILD_DATE} \
  org.opencontainers.image.revision=${BUILD_REF} \
  org.opencontainers.image.version=${BUILD_VERSION}
