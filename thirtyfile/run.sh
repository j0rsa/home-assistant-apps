#!/usr/bin/with-contenv bashio
# shellcheck shell=bash
set -euo pipefail

# Accounts, settings, the database and secret.key live in the app's /data (included in
# backups). A subfolder keeps them apart from the Supervisor's options.json.
export THIRTYFILE_DATA=/data/thirtyfile
# ThirtyFile's built-in storage ("My files", "All files", team spaces) also lives in /data.
# It must not sit inside a Home Assistant folder: ThirtyFile refuses to show a folder
# that contains its storage as a space, and every HA folder is shown as one below.
export THIRTYFILE_STORAGE=/data/storage
mkdir -p "${THIRTYFILE_DATA}" "${THIRTYFILE_STORAGE}"

# The Home Assistant folders mapped in config.yaml, shown as spaces (name|path).
HA_FOLDERS=(
    "Home Assistant|/homeassistant"
    "Share|/share"
    "Media|/media"
    "Backup|/backup"
    "SSL|/ssl"
    "App configs|/app_configs"
    "Local apps|/local_apps"
)
PROVISIONED="${THIRTYFILE_DATA}/.ha-folder-spaces"

FIRST_START=false
[[ -e "${THIRTYFILE_DATA}/drive.db" ]] || FIRST_START=true

ADMIN_PASSWORD=""
if [[ "${FIRST_START}" == "true" ]]; then
    # ThirtyFile creates the admin account from this on the first start only. Without the
    # option, make the password here (instead of letting ThirtyFile do it) so the first
    # start can sign in once and add the Home Assistant folders as spaces.
    if bashio::config.has_value 'admin_password'; then
        ADMIN_PASSWORD=$(bashio::config 'admin_password')
    else
        # Finite input, so no SIGPIPE trips pipefail
        ADMIN_PASSWORD=$(head -c 48 /dev/urandom | base64 | tr -dc 'A-Za-z0-9')
        ADMIN_PASSWORD="${ADMIN_PASSWORD:0:20}"
        bashio::log.warning "First start: created the admin account 'admin' with password: ${ADMIN_PASSWORD}"
        bashio::log.warning "Sign in and change it right away (account menu › Password)."
    fi
    export THIRTYFILE_ADMIN_PASSWORD="${ADMIN_PASSWORD}"
elif bashio::config.has_value 'admin_password'; then
    bashio::log.info "admin_password is only used on the first start; change the password in ThirtyFile."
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

# THIRTYFILE_RUN_AS is deliberately not set: the server keeps running as root so it can
# read and write the Home Assistant folders, which belong to root.

# Signs in as admin once ThirtyFile is up and adds every mapped Home Assistant folder as
# a space owned by the admin. Runs in the background on the first start only; a folder
# that is already shown by a space is left as it is.
add_ha_folder_spaces() {
    local base="http://127.0.0.1:8080" jar code name path entry added=0
    for _ in $(seq 1 120); do
        curl -fs -o /dev/null "${base}/api/health" && break
        sleep 1
    done
    jar=$(mktemp)
    chmod 600 "${jar}"
    code=$(jq -n --arg p "${ADMIN_PASSWORD}" '{username: "admin", password: $p}' |
        curl -s -o /dev/null -w '%{http_code}' -c "${jar}" -H 'Content-Type: application/json' \
            --data-binary @- "${base}/api/auth/login") || code=000
    if [[ "${code}" != "200" ]]; then
        bashio::log.warning "Could not sign in to add the Home Assistant folders (HTTP ${code}); add them under Control panel › Spaces › New folder space."
        rm -f "${jar}"
        return 0
    fi
    for entry in "${HA_FOLDERS[@]}"; do
        name="${entry%%|*}"
        path="${entry#*|}"
        [[ -d "${path}" ]] || continue
        code=$(jq -n --arg n "${name}" --arg p "${path}" '{name: $n, source_path: $p}' |
            curl -s -o /dev/null -w '%{http_code}' -b "${jar}" -H 'Content-Type: application/json' \
                --data-binary @- "${base}/api/drives") || code=000
        case "${code}" in
            200|201) bashio::log.info "Added ${path} as the space '${name}'"; added=$((added + 1)) ;;
            409) bashio::log.info "${path} is already shown as a space" ;;
            *) bashio::log.warning "Could not add ${path} as a space (HTTP ${code})" ;;
        esac
    done
    rm -f "${jar}"
    touch "${PROVISIONED}"
    bashio::log.info "Home Assistant folders added as spaces: ${added}"
}

bashio::log.info "Data: ${THIRTYFILE_DATA}, storage: ${THIRTYFILE_STORAGE}"
bashio::log.info "Trash: ${THIRTYFILE_TRASH_DAYS} days, max upload: ${THIRTYFILE_MAX_UPLOAD_MB} MB (0 = no limit), secure cookie: ${THIRTYFILE_SECURE_COOKIE}, trust proxy: ${THIRTYFILE_TRUST_PROXY:-false}, log: ${RUST_LOG}"

if [[ "${FIRST_START}" == "true" ]]; then
    add_ha_folder_spaces &
elif [[ ! -e "${PROVISIONED}" ]]; then
    bashio::log.info "To show the Home Assistant folders, add them under Control panel › Spaces › New folder space (/homeassistant, /share, /media, /backup, /ssl, /app_configs, /local_apps)."
fi

bashio::log.info "Starting ThirtyFile"
exec thirtyfile
