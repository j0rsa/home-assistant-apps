ARG BUILD_FROM=ghcr.io/home-assistant/base:3.24

# The upstream image is FROM scratch (a single static musl binary, no shell), so the
# binary is moved onto the HA base image to read the app options with bashio.
# Pinned by tag and multi-arch index digest; Renovate updates both.
FROM ghcr.io/thirtyfile/thirtyfile:1.5.1@sha256:e3b9053ff521ad98386d4c5a62a5df0df004281e429f431d8366f3c0b0c56b99 AS upstream

FROM ${BUILD_FROM}

COPY --from=upstream /usr/local/bin/thirtyfile /usr/local/bin/thirtyfile
# Apache-2.0 licence and the notices of the bundled libraries, kept as upstream ships them
COPY --from=upstream /usr/share/licenses/thirtyfile /usr/share/licenses/thirtyfile

# Smoke test: the copied binary must run on this base.
COPY run.sh /
RUN chmod a+x /run.sh && \
    thirtyfile --version

# Same check upstream's image uses; lets the Supervisor know when startup is done.
HEALTHCHECK --interval=30s --timeout=10s --start-period=20s --retries=3 CMD ["thirtyfile", "health"]

CMD ["/run.sh"]

ARG BUILD_VERSION
ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_REF

LABEL \
  io.hass.version=${BUILD_VERSION} \
  io.hass.type="addon" \
  io.hass.arch="${BUILD_ARCH}" \
  org.opencontainers.image.licenses="Apache-2.0 AND MIT" \
  org.opencontainers.image.title="ThirtyFile Home Assistant app" \
  org.opencontainers.image.description="Self-hosted file manager that looks and works like Windows File Explorer" \
  org.opencontainers.image.created=${BUILD_DATE} \
  org.opencontainers.image.revision=${BUILD_REF} \
  org.opencontainers.image.version=${BUILD_VERSION}
