ARG BUILD_FROM=ghcr.io/home-assistant/base:3.24

# Extract UI static files from upstream image
FROM gravitl/netmaker-ui:v1.8.0 AS upstream

FROM ${BUILD_FROM}

RUN apk add --no-cache nginx

COPY --from=upstream /usr/share/nginx/html /usr/share/nginx/html

# Smoke test: fail the build if the copied web root has no index page.
COPY run.sh /
RUN chmod a+x /run.sh && \
    test -s /usr/share/nginx/html/index.html && \
    nginx -v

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
