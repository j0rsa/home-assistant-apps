#!/usr/bin/with-contenv bashio
# shellcheck shell=bash
set -euo pipefail
umask 077

# Accounts, settings, the database and secret.key live in the app's /data (included in
# backups). A subfolder keeps them apart from the Supervisor's options.json.
export THIRTYFILE_DATA=/data/thirtyfile
# ThirtyFile's built-in storage ("My files", "All files", team spaces) also lives in /data.
# It must not sit inside a Home Assistant folder: ThirtyFile refuses to show a folder
# that contains its storage as a space, and every HA folder is shown as one.
export THIRTYFILE_STORAGE=/data/storage
mkdir -p "${THIRTYFILE_DATA}" "${THIRTYFILE_STORAGE}"

# The sidebar panel signs in as "admin" by itself. That account's password is the
# admin_password option: the user also uses it for SFTP, direct sign-in and to confirm
# actions inside ThirtyFile (new users, app passwords for WebDAV). Without the option, one
# is generated once and printed to this log. The Ingress proxy reads it from /data and,
# should the password be changed inside ThirtyFile, sets it back to this value.
SECRET_DIR=/data/thirtyfile-ingress
SECRET_FILE="${SECRET_DIR}/admin.secret"
mkdir -p "${SECRET_DIR}"
chmod 700 "${SECRET_DIR}"
if bashio::config.has_value 'admin_password'; then
    ADMIN_PASSWORD=$(bashio::config 'admin_password')
    if (( ${#ADMIN_PASSWORD} < 8 )); then
        bashio::exit.nok "admin_password must be at least 8 characters"
    fi
    if [[ -s "${SECRET_FILE}" && "$(cat "${SECRET_FILE}")" != "${ADMIN_PASSWORD}" ]]; then
        bashio::log.info "admin_password changed; the 'admin' account will use the new password"
        # Tells the Ingress proxy to apply it instead of reusing its saved session
        touch "${SECRET_DIR}/apply-password"
    fi
elif [[ -s "${SECRET_FILE}" ]]; then
    ADMIN_PASSWORD=$(cat "${SECRET_FILE}")
else
    # Finite input, so no SIGPIPE trips pipefail
    ADMIN_PASSWORD=$(head -c 48 /dev/urandom | base64 | tr -dc 'A-Za-z0-9')
    ADMIN_PASSWORD="${ADMIN_PASSWORD:0:16}"
    bashio::log.warning "Created the password of ThirtyFile's 'admin' account: ${ADMIN_PASSWORD}"
    bashio::log.warning "You only need it for SFTP, direct sign-in and confirmations; set admin_password to choose your own."
fi
printf '%s' "${ADMIN_PASSWORD}" > "${SECRET_FILE}"
chmod 600 "${SECRET_FILE}"
if [[ ! -e "${THIRTYFILE_DATA}/drive.db" ]]; then
    export THIRTYFILE_ADMIN_PASSWORD="${ADMIN_PASSWORD}"
fi
unset ADMIN_PASSWORD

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
case "${LOG_LEVEL}" in
    debug|trace) export TF_INGRESS_LOG=DEBUG ;;
    error) export TF_INGRESS_LOG=ERROR ;;
    *) export TF_INGRESS_LOG=INFO ;;
esac

# ThirtyFile listens on 8080 (reached by the Ingress proxy, and directly only if port 8080
# is published on the Network tab); the proxy listens on 8099 for Ingress.
export THIRTYFILE_ADDR=0.0.0.0:8080
export THIRTYFILE_SFTP_ADDR=0.0.0.0:2022

# THIRTYFILE_RUN_AS is deliberately not set: the server keeps running as root so it can
# read and write the Home Assistant folders, which belong to root.

bashio::log.info "Data: ${THIRTYFILE_DATA}, storage: ${THIRTYFILE_STORAGE}"
bashio::log.info "Trash: ${THIRTYFILE_TRASH_DAYS} days, max upload: ${THIRTYFILE_MAX_UPLOAD_MB} MB (0 = no limit), secure cookie: ${THIRTYFILE_SECURE_COOKIE}, trust proxy: ${THIRTYFILE_TRUST_PROXY:-false}, log: ${RUST_LOG}"
bashio::log.info "Starting ThirtyFile and the Ingress proxy"

thirtyfile &
TF_PID=$!
# The proxy doesn't need the admin password from the environment
env -u THIRTYFILE_ADMIN_PASSWORD python3 -I /usr/local/lib/thirtyfile-ingress/proxy.py &
PROXY_PID=$!

stop() {
    kill -TERM "${PROXY_PID}" "${TF_PID}" 2>/dev/null || true
}
trap stop TERM INT

# Either one exiting stops the app, so the Supervisor's watchdog restarts both.
set +e
wait -n "${TF_PID}" "${PROXY_PID}"
CODE=$?
stop
wait
bashio::log.info "Stopped (exit code ${CODE})"
exit "${CODE}"
