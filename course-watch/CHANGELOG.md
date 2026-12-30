# Changelog

## 3.25

- Update upstream from `3.24` to `3.25` ([compare](https://github.com/home-assistant/docker-base/compare/v3.24...v3.25))
## 2.2.2-1

- Rebuild images after codenotary/`app_config` migration so CI publishes updated manifests

## 2.2.2

- Remove deprecated `codenotary` field from config and build metadata

## 2.2.1

- Update base image to Alpine 3.24

## 2.2.0

- Add resizable sidebar with width persisted in localStorage
- Add auto-collapse of other courses when a video is opened, keeping active course expanded
- Add aim button next to episode title to scroll and focus the active episode in the sidebar

## 2.1.2

- Fix eager video preloading by setting preload="none" on the video element

## 2.1.1

- Fix missing envsubst command by installing gettext package

## 2.0.0

- Replace Python HTTP server with nginx
- Add MP4 pseudo-streaming via ngx_http_mp4_module (moov atom / start key-frame)
- Port WebDAV proxy logic to nginx location blocks with Range header forwarding
- Switch base image from Python Alpine to plain Alpine (smaller image)
- Generate nginx config at startup with envsubst for auth and media_url
- Conditionally include relative-path proxy block only when media_url is set

## 1.1.0

- Add loading spinner overlay when switching to a new video
- Fix player pausing current video immediately on selection
- Improve course title readability: remove italic, larger size, primary text colour
- Add Expand all / Collapse all buttons to sidebar
- Hide Expand/Collapse controls while search is active

## 1.0.2

- Fix proxy URL resolution behind HA ingress (use page-relative path)
- Humanise course and section names in the UI (replace _ - . with spaces, title-case)

## 1.0.1

- Fix share volume mapping to read-only
- Fix port conflict by removing host port binding — ingress-only access

## 1.0.0

- Add initial release
- Add hierarchical course browser (courses → sections → videos)
- Add real-time video search with highlighted matches
- Add WebDAV proxy with Basic Auth support
- Add automatic SRT-to-WebVTT subtitle conversion
- Add playback speed keyboard shortcuts with on-screen toast
- Add previous/next video navigation
- Add Home Assistant ingress support
- Add courses.json served from /share/course-watch/
