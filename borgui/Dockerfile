ARG UPSTREAM_IMAGE=ainullcode/borg-ui:2.4.12
ARG BUILD_FROM=ghcr.io/home-assistant/base-ubuntu:26.04

FROM ${UPSTREAM_IMAGE} AS upstream

FROM ${BUILD_FROM}

ARG BUILD_VERSION
ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_REF

# Runtime deps for the copied Python 3.12 extensions (lib-dynload) and borg tools.
# libfuse3-dev replaced with libfuse3-3 (runtime only); added the full set of
# .so deps found in python3.12/lib-dynload via objdump/strings scan.
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        ca-certificates \
        cron \
        curl \
        fuse3 \
        gosu \
        libacl1 \
        libbz2-1.0 \
        libcrypt1 \
        libffi8 \
        libgdbm6t64 \
        liblz4-1 \
        liblzma5 \
        libncursesw6 \
        libreadline8t64 \
        libsqlite3-0 \
        libssl3 \
        libtinfo6 \
        libuuid1 \
        libxxhash0 \
        libzstd1 \
        openssh-client \
        rsync \
        sshfs \
        sshpass \
        sudo \
        zlib1g \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Copy whole upstream trees rather than individual paths, so files upstream moves or
# adds inside them come along (2.4.11 moved the borg 1 launcher to
# /usr/local/libexec/borg-ui and added /opt/borg1-read, which per-path copies missed).
# The HA base image keeps nothing in /usr/local (only empty standard dirs) or /opt.
# /usr/local: Python 3.12 + site-packages (borg 1, app deps) and the borg wrappers.
# /opt: borg2-venv, borg1-read and the borg-ui agent wheelhouse.
COPY --from=upstream /usr/local /usr/local
COPY --from=upstream /opt /opt
COPY --from=upstream /usr/bin/rclone /usr/bin/rclone
COPY --from=upstream /app /app
COPY --from=upstream /entrypoint.sh /entrypoint.sh

# Register the shared Python library and set up borg user, groups, directories.
# Ends with a smoke test that fails the build if the copied upstream tools no longer
# run here: importing app.core.borg runs the same borg check the app does at startup.
RUN ldconfig && \
    mkdir -p \
        /data /data/ssh_keys /data/borg_keys /data/logs /data/config \
        /backups /var/log/borg /etc/borg \
        /home/borg/.ssh /home/borg/.cache/borg /etc/cron.d && \
    groupadd -g 1001 borg && \
    useradd -m -u 1001 -g 1001 -s /bin/bash borg && \
    usermod -a -G sudo borg && \
    groupadd -f fuse && \
    usermod -a -G fuse borg && \
    echo "borg ALL=(ALL) NOPASSWD: /usr/bin/borg, /usr/bin/crontab, /usr/bin/apt-get" >> /etc/sudoers && \
    sed -i 's/^#user_allow_other/user_allow_other/' /etc/fuse.conf && \
    chown -R borg:borg /app /data /backups /var/log/borg /etc/borg /home/borg && \
    chmod -R 755 /app /data /backups /var/log/borg /etc/borg && \
    chmod 700 /home/borg/.ssh /home/borg/.cache/borg && \
    python3 -c "from cryptography.fernet import Fernet; import sqlite3; import hashlib" && \
    borg --version && borg2 --version && rclone version >/dev/null && \
    cd /app && PYTHONPATH=/app DATA_DIR=/data python3 -c "from app.core.borg import borg"

ENV PYTHONPATH=/app
ENV DATA_DIR=/data
ENV BORG_CACHE_DIR=/home/borg/.cache/borg
ENV PORT=8081
ENV OPENSSL_armcap=0

COPY run.sh /run-ha.sh
RUN chmod a+x /run-ha.sh

CMD ["/run-ha.sh"]

LABEL \
  io.hass.version=${BUILD_VERSION} \
  io.hass.type="addon" \
  io.hass.arch="${BUILD_ARCH}" \
  org.opencontainers.image.licenses="MIT" \
  org.opencontainers.image.created=${BUILD_DATE} \
  org.opencontainers.image.revision=${BUILD_REF} \
  org.opencontainers.image.version=${BUILD_VERSION}
