#!/usr/bin/with-contenv bashio
# shellcheck shell=bash
set -euo pipefail

# Accounts, settings, the database and secret.key live in the app's /data (included in
# backups). A subfolder keeps them apart from the Supervisor's options.json.
export THIRTYFILE_DATA=/data/thirtyfile
mkdir -p "${THIRTYFILE_DATA}"

# Files of the built-in storage location: a user-visible folder under /share or /media.
STORAGE_PATH=$(bashio::config 'storage_path')
STORAGE_PATH="${STORAGE_PATH%/}"
case "${STORAGE_PATH}" in
    /share/?*|/media/?*) ;;
    *) bashio::exit.nok "storage_path must be a folder under /share or /media (got '${STORAGE_PATH}')" ;;
esac
mkdir -p "${STORAGE_PATH}"
export THIRTYFILE_STORAGE="${STORAGE_PATH}"

# Used by ThirtyFile on the first start only, to create the admin account. Left empty,
# ThirtyFile makes a random password and prints it to this log once.
if bashio::config.has_value 'admin_password'; then
    THIRTYFILE_ADMIN_PASSWORD=$(bashio::config 'admin_password')
    export THIRTYFILE_ADMIN_PASSWORD
fi

THIRTYFILE_TRASH_DAYS=$(bashio::config 'trash_days')
THIRTYFILE_MAX_UPLOAD_MB=$(bashio::config 'max_upload_mb')
THIRTYFILE_SECURE_COOKIE=$(bashio::config 'secure_cookie')
LOG_LEVEL=$(bashio::config 'log_level')
export THIRTYFILE_TRASH_DAYS THIRTYFILE_MAX_UPLOAD_MB THIRTYFILE_SECURE_COOKIE
export RUST_LOG="thirtyfile=${LOG_LEVEL}"
if bashio::config.has_value 'trust_proxy'; then
    THIRTYFILE_TRUST_PROXY=$(bashio::config 'trust_proxy')
    export THIRTYFILE_TRUST_PROXY
fi

# Listen addresses inside the container; the host ports are set on the Network tab.
export THIRTYFILE_ADDR=0.0.0.0:8080
export THIRTYFILE_SFTP_ADDR=0.0.0.0:2022

# THIRTYFILE_RUN_AS is deliberately not set: the server keeps running as root, like the
# other file apps here, so it can read and write the Home Assistant folders mapped in
# (/share, /media; /backup is read-only).

bashio::log.info "Data: ${THIRTYFILE_DATA}, files: ${THIRTYFILE_STORAGE}"
bashio::log.info "Trash: ${THIRTYFILE_TRASH_DAYS} days, max upload: ${THIRTYFILE_MAX_UPLOAD_MB} MB (0 = no limit), secure cookie: ${THIRTYFILE_SECURE_COOKIE}, trust proxy: ${THIRTYFILE_TRUST_PROXY:-false}, log: ${RUST_LOG}"
bashio::log.info "Starting ThirtyFile"

exec thirtyfile
