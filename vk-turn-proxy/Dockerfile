ARG BUILD_FROM=ghcr.io/home-assistant/base-ubuntu:26.04
ARG UPSTREAM_IMAGE=ghcr.io/cacggghp/vk-turn-proxy:v1.8.3

FROM ${UPSTREAM_IMAGE} AS upstream
FROM ${BUILD_FROM}

ARG BUILD_VERSION
ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_REF

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates tzdata \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* /tmp/* /var/tmp/*

WORKDIR /app
# Whole upstream /app (vk-turn-proxy + docker-entrypoint.sh), so new files come along.
COPY --from=upstream /app /app
COPY run.sh /run.sh
# Smoke test: the binary must start on this base (no --version flag; -h exits 0).
RUN chmod +x /app/docker-entrypoint.sh /app/vk-turn-proxy /run.sh && \
    /app/vk-turn-proxy -h >/dev/null 2>&1

EXPOSE 56000/udp

CMD ["/run.sh"]

LABEL \
  io.hass.version=${BUILD_VERSION} \
  io.hass.type="addon" \
  io.hass.arch="${BUILD_ARCH}" \
  org.opencontainers.image.licenses="MIT" \
  org.opencontainers.image.created=${BUILD_DATE} \
  org.opencontainers.image.revision=${BUILD_REF} \
  org.opencontainers.image.version=${BUILD_VERSION}
