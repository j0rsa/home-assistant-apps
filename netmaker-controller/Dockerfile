ARG BUILD_FROM=ghcr.io/home-assistant/base:3.24

# Extract netmaker binary from upstream image
FROM gravitl/netmaker:v1.8.0 AS upstream

FROM ${BUILD_FROM}

RUN apk add --no-cache curl

COPY --from=upstream /root/netmaker /usr/local/bin/netmaker
# Smoke test: the binary must start on this base (netmaker has no --version; -h exits 0).
RUN chmod +x /usr/local/bin/netmaker && \
    netmaker -h >/dev/null 2>&1

COPY run.sh /
RUN chmod a+x /run.sh

CMD ["/run.sh"]

ARG BUILD_VERSION
ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_REF

LABEL \
  io.hass.version=${BUILD_VERSION} \
  io.hass.type="addon" \
  io.hass.arch="${BUILD_ARCH}" \
  org.opencontainers.image.licenses="MIT" \
  org.opencontainers.image.created=${BUILD_DATE} \
  org.opencontainers.image.revision=${BUILD_REF} \
  org.opencontainers.image.version=${BUILD_VERSION}
