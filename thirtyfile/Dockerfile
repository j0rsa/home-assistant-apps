ARG BUILD_FROM=ghcr.io/home-assistant/base:3.24

# The upstream image is FROM scratch (a single static musl binary, no shell), so the
# binary is moved onto the HA base image, next to the Ingress proxy.
# Pinned by tag and multi-arch index digest; Renovate updates both.
FROM ghcr.io/thirtyfile/thirtyfile:1.5.1@sha256:e3b9053ff521ad98386d4c5a62a5df0df004281e429f431d8366f3c0b0c56b99 AS upstream

FROM ${BUILD_FROM}

# Python + aiohttp for the Ingress proxy (sub-path and automatic sign-in)
RUN apk add --no-cache python3 py3-aiohttp

COPY --from=upstream /usr/local/bin/thirtyfile /usr/local/bin/thirtyfile
# Apache-2.0 licence and the notices of the bundled libraries, kept as upstream ships them
COPY --from=upstream /usr/share/licenses/thirtyfile /usr/share/licenses/thirtyfile

COPY ingress/proxy.py /usr/local/lib/thirtyfile-ingress/proxy.py
COPY run.sh /

# Smoke test: the binary must run on this base, and the Ingress rewrites must still match
# this ThirtyFile version's web app (a temporary server is started for the check), so an
# upstream update that would break the sidebar panel fails the build instead of shipping.
RUN chmod a+x /run.sh && \
    thirtyfile --version && \
    python3 -I -c "import aiohttp" && \
    check_dir="$(mktemp -d)" && \
    { THIRTYFILE_DATA="${check_dir}/data" THIRTYFILE_STORAGE="${check_dir}/storage" \
      THIRTYFILE_ADDR=127.0.0.1:8080 THIRTYFILE_SFTP_ADDR=127.0.0.1:2022 \
      THIRTYFILE_ADMIN_PASSWORD=build-time-check-only thirtyfile > "${check_dir}/server.log" 2>&1 & } && \
    server_pid=$! && \
    if python3 -I /usr/local/lib/thirtyfile-ingress/proxy.py --self-check; then rc=0; else rc=1; cat "${check_dir}/server.log"; fi && \
    kill "${server_pid}" && wait "${server_pid}" 2>/dev/null; \
    rm -rf "${check_dir:?}" && exit "${rc}"

# ThirtyFile's own check plus the Ingress proxy; lets the Supervisor know when startup is done.
HEALTHCHECK --interval=30s --timeout=10s --start-period=30s --retries=3 \
    CMD thirtyfile health && curl -fs -o /dev/null http://127.0.0.1:8099/__health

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
