# Changelog

## 1.114.2

- Update upstream from `1.114.1` to `1.114.2` ([compare](https://github.com/BerriAI/litellm/compare/v1.114.1...v1.114.2))
- Upstream v1.114.2 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.114.2))
- Cost tracking and pricing:** Set `LITELLM_ENABLE_EXPERIMENTAL_SPEND_RECONCILIATION=true` or `LITELLM_ENABLE_EXPERIMENTAL_PROMPT_CACHE_ALERTS=true` to keep using either feature (#59822)
- Vertex AI and Gemini:** Changed Gemini request handling to read model behavior from `gemini_` cost map flags before the model name (#59507)
- Cost tracking and pricing:** Changed spend reconciliation and prompt cache alerts to stay off unless their `LITELLM_ENABLE_EXPERIMENTAL_*` flag is on (#59822)
- Keys, teams and auth:** Added `scim_settings.attribute_mapping.userName: user_id` so Entra SCIM updates stop hitting `DuplicateTargetEntries` (#59809)
- Keys, teams and auth:** Fixed `POST /customer/new` returning 422 when a customer has per-model `model_rpm_limit` or `model_tpm_limit`, broken since v1.114.1 (#59803)
## 1.114.1

- Update upstream from `1.114.0` to `1.114.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.114.0...v1.114.1))
- Upstream v1.114.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.114.1))
- MCP:** Add your identity provider's host to `user_url_allowed_hosts` if MCP OAuth sign-in uses an internal address (#59548)
- MCP:** If the gateway reaches the internet only through an HTTP proxy, set `litellm_settings.user_url_validation: false` (#59548)
- MCP:** Set `token_url` or `registration_url` to the final URL if your OAuth token or registration URL redirects (#59548)
- MCP:** Set the base URL or allowlist the host for OpenAPI-based MCP tools that call an internal or redirecting API (#59548)
- MCP:** `litellm_settings.user_url_validation: false` restores the old MCP behavior but turns off all outbound URL checks (#59548)
- Guardrails:** Read plain dict values in custom code guardrails, or set `full_request_metadata: true` on the guardrail (#59548)
- Cost tracking and pricing:** Set `general_settings.bill_all_guardrail_entries_on_failure: true` to bill custom guardrail costs on failures (#59548)
- Keys, teams and auth:** Send a `Content-Type` that matches the request body, mislabeled requests can now get 401 or 403 (#59548)
- MCP:** Changed OAuth token and registration requests to reach internal addresses only when allowlisted (#59548)
- MCP:** Changed OAuth token and registration requests to stop following redirects (#59548)
- MCP:** Changed OpenAPI tool calls to stop following redirects to another host (#59548)
- Guardrails:** Changed custom code guardrails to receive plain values, and `user_api_key_auth` is no longer passed (#59548)
- Cost tracking and pricing:** Changed failed requests to leave out custom guardrail costs unless `bill_all_guardrail_entries_on_failure` is on (#59548)
- Keys, teams and auth:** Fixed key settings not applying to requests whose `Content-Type` does not match the body (#59548)
- Other:** Fixed JSON request bodies sent as UTF-16 failing with a 400 error (#59548)
- Logging and observability:** Fixed spend log rows with a wrongly typed field being dropped, the field is now left empty (#59548)
- Other providers:** Fixed Fireworks calls on `/v1/messages`, `generateContent` and Interactions dropping the FireRouter response headers (#59339) Also in [1.112.9](https://github.com/BerriAI/litellm/releases/tag/v1.112.9), [1.113.7](https://github.com/BerriAI/litellm/releases/tag/v1.113.7)
- Deployment:** Fixed proxy startup failing with `TypeError: NoneType takes no arguments` without `a2a-sdk`, broken since v1.114.0 (#57905)
## 1.114.0

- Update upstream from `1.113.5` to `1.114.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.113.5...v1.114.0))
- Upstream v1.113.6 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.113.6))
- Vector stores:** Fixed project vector store allowlists not applying to `/v1/rag/query` and other vector store routes (#57446) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- MCP:** Changed `x-mcp-debug-outbound-url` to show only the upstream scheme, host and port (#56446) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Guardrails:** Fixed Lakera `flagged` verdicts being ignored for categories that `category_thresholds` does not cover (#56108) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Guardrails:** Changed adding `opted_out_global_guardrails` to keys and teams to proxy admins only (#57158) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Caching:** Changed exact response cache entries to be kept per caller instead of shared across callers (#57168) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Cost tracking and pricing:** Added `scheduled_pricing` so cost map prices switch on a set date without a reload (#55376, #56321, #56688) Also in [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Cost tracking and pricing:** Fixed spend not logged when `model_map_information` is excluded and `use_spend_logs_ledger` is off (#55313) Also in [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Keys, teams and auth:** Fixed invite links staying usable after `expires_at` until UTC midnight (#56445) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Keys, teams and auth:** Fixed team admins seeing every team of a user on `GET /v2/user/info` instead of only shared teams (#56447) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Keys, teams and auth:** Fixed key model allowlists not applying to custom auth keys when `custom_auth_run_common_checks` is on (#57144) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Keys, teams and auth:** Fixed internal users who sign in through OAuth2 Proxy getting no role on role-scoped routes (#57147) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Keys, teams and auth:** Fixed keys with a stored `config` skipping key model and fallback checks (#57149) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Keys, teams and auth:** Fixed org admins being able to delete proxy admin accounts through `/user/delete` and bulk delete (#57155) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Keys, teams and auth:** Fixed `/token` accepting gateway authorization codes that were minted for another purpose (#57187) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Keys, teams and auth:** Fixed `/user/info` returning stored team callback settings in its team rows (#57445) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Keys, teams and auth:** Fixed personal keys with no model list showing the whole model catalog instead of the owner's models (#57447) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Keys, teams and auth:** Fixed key and team access settings applying unevenly to MCP tool selection, pass-through and team guardrails (#58930) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Keys, teams and auth:** Changed `/audit` endpoints to require the proxy admin or proxy admin viewer role (#57202) Also in [1.108.32](https://github.com/BerriAI/litellm/releases/tag/v1.108.32), [1.112.8](https://github.com/BerriAI/litellm/releases/tag/v1.112.8), [1.114.0](https://github.com/BerriAI/litellm/releases/tag/v1.114.0)
- Other:** Fixed stored models with `provider_affinity_header` or `daily_reset_time` failing to update, block or delete (#58749)
- Upstream v1.114.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.114.0))
- Cost tracking and pricing:** Call the previous model by its own name if `gpt-sol-latest` or `gpt-astra-latest` must keep its old version (#56158)
- Messages API:** Set a default effort to keep `medium`, since adaptive thinking with no effort now uses `high` and bills more output (#55707)
- Routing and fallbacks:** Set key, team and JWT access, limits and budgets on the versioned model instead of its `latest` alias (#55226, #55762)
- Keys, teams and auth:** Add `/fal_ai` to `allowed_passthrough_routes` on keys or teams that use it (#56050)
- Keys, teams and auth:** Add an enterprise license or stop sending `model_max_budget` to `/user/update`, `/user/bulk_update` and `/customer/new` (#56058)
- Anthropic:** Set `drop_params` on Opus 5.5, Fable and Mythos deployments if clients send `reasoning_effort: none` (#55848)
- Azure:** Remove unsupported reasoning `mode` values from Azure requests or set `drop_params` (#56418)
- Deployment:** Upgrade pip installs with `pip install 'litellm[proxy]==1.114.0'` so `meteorjson` installs, or the proxy fails to start (#57948)
- Cost tracking and pricing:** Set `use_spend_logs_ledger: true` to keep every request on the SpendLogs ledger (#58604) Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)
- Cost tracking and pricing:** Added reconciliation of recorded spend against provider bills for OpenAI, Bedrock, Azure and Vertex AI (#55259)
- Other providers:** Added Lyceum as a built-in OpenAI-compatible provider with cost logging (#55796)
- Routing and fallbacks:** Added `stream_ttft_timeout` to bound time to first streamed output and trigger fallbacks (#55735)
- Routing and fallbacks:** Fixed fallbacks not being tried for requests that use a `model_group_alias` (#55818)
- Agents:** Added Okta application bindings to the dashboard agent detail view (#53606, #53607, #53609, #53613, #53615)
- Performance:** Fixed proxy pods exhausting Postgres connections by draining spend deliveries all at once, broken since v1.111.0 (#56511)
- Performance:** Fixed memory growth from legacy loggers collecting a finalizer on every request (#58121)
- Other:** Fixed `Bad file descriptor` 500 `Connection error` on healthy requests under timeout load by requiring uvloop 0.23.0 (#54887)
- Logging and observability:** Fixed Langfuse OTel v2 root observations logging raw prompts and replies despite redaction and `mask_input`, broken since v1.101.0 (#55716)
- Keys, teams and auth:** Fixed the cached master key carrying one end user's budget and rate limits to later end users (#56015)
- Fixed 400 on `/v1/chat/completions` for reasoning-only assistant messages sent with no `content` (#55539, #55615)
- Fixed `gpt-6-cyber` cache writes above 272K input tokens being billed at the short context rate (#55847)
- Fixed OpenAI wildcard model discovery ignoring `check_provider_endpoint`, gateway subpaths and `OPENAI_BASE_URL` (#55863)
- Fixed 400 for `reasoning_effort: none` on `azure/gpt-6.1-terra` (#55750)
- Fixed 500 on Azure file and fine-tuning calls that use config Entra ID credentials (#55908)
- Fixed `azure_ai` deprecation dates for `DeepSeek-V4-Flash-0731` and four Cohere rows (#56098)
- Fixed by-id response calls on Azure AI Claude returning an id format error instead of a not supported error, broken since v1.103.2 (#56146)
- Fixed Azure MAI image edits returning 400 when the request sends `n=1` (#56148)
- Changed Azure chat to prefer deployment Entra credentials over ambient keys, with API key optional for Foundry (#55821)
- Changed Azure chat to refuse unsupported reasoning `mode` objects unless `drop_params` drops them (#56418)
- Fixed spend being charged for Anthropic refusals that Anthropic does not bill (#54722)
- Fixed silent removal of unpaired advisor blocks under `drop_params` and slower history stripping (#55260)
- Fixed `drop_params` not stripping per-message `output_config.effort` on Claude models that reject it (#55803)
- Fixed `reasoning_effort` none not disabling thinking on Claude 5 models that think by default (#55848)
- Fixed `reasoning_effort` `xhigh` being rejected on Claude 5+ models newer than the cost map (#55880)
- Fixed Anthropic 400 when `thinking` is dropped but `clear_thinking_20251015` is kept (#55928)
- Fixed refusals from pass-through hosts other than `api.anthropic.com` being logged at $0 (#55941)
- Changed `claude-opus-4-8` to drop `speed=fast` with `drop_params` since Anthropic removed fast mode (#55288)
- Added Amazon Ergo-1.0 on Bedrock to the cost map for global and us inference profiles (#55517)
- Added Bedrock Daybreak Blue GPT-6 Sol and Luna to the cost map (#55551)
- Added Bedrock `openai.gpt-6-cyber` with pricing for us, global and Mantle rows (#55594)
- Added a warning when a Bedrock application inference profile ARN has no `base_model` and logs $0 spend (#55634)
- Fixed Bedrock refusing unsupported `service_tier` values even when `drop_params` is set (#48860)
- Fixed under-billed spend on interrupted Bedrock `/v1/chat/completions` streams (#54542)
- Fixed S3 Vectors knowledge base hits sharing one filename, and `file_id` is now the file uri (#54575)
- Fixed Bedrock GovCloud prices for `gpt-5.6-luna`, `gpt-5.6-terra` and `gpt-5.4` to match AWS model cards (#55326)
- Fixed 400 from Bedrock Converse when sending `extra_body` (#55398)
- Fixed Bedrock Converse stripping `null` values from tool schemas on chat, Responses and `/v1/messages`, broken since v1.80.10 (#55598)
- Fixed `/v1/messages` stripping `cache_control` for Bedrock Nova models (#55813)
- Fixed native Llama streams losing token counts and reporting the wrong finish reason (#55890)
- Fixed `bedrock/openai/` streaming returning empty deltas and zero usage (#56149)
- Fixed get, cancel and delete of stored Responses on Bedrock Runtime and Mantle (#56150)
- Fixed Bedrock `/v1/messages` failing for up to a minute when container credentials are refetched before expiry, broken since v1.111.0 (#56283) Also in [1.113.1](https://github.com/BerriAI/litellm/releases/tag/v1.113.1)
- Fixed Bedrock flex and priority tier requests billing at the standard rate for 117 models (#56374)
- Fixed token counts on `bedrock/mantle/` models sending a failing request first and 404 or 400 on Mantle deployments (#56414)
- Fixed 400 `missing field messages` on Bedrock Invoke for Qwen3 and newer Mistral models (#56664)
- Fixed `bedrock/invoke` Mistral Large 2407 and Pixtral Large streams returning no text or usage (#56670)
- Changed GovCloud Opus 5 and Opus 4.8 profiles to use native structured output for `json_schema` requests (#55864)
- Improved the thinking 400 for an inference profile ARN without `base_model` to name `base_model` (#53487)
- Added cost tracking for `gemini/gemini-4-live` and `gemini/gemini-4-live-translate` (#55746)
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.114.0))
## 1.113.5

- Update upstream from `1.113.4` to `1.113.5` ([compare](https://github.com/BerriAI/litellm/compare/v1.113.4...v1.113.5))
- Upstream v1.113.5 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.113.5))
- Cost tracking and pricing:** Set `use_spend_logs_ledger: true` to keep every request on the SpendLogs ledger (#58604) Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)
- Caching:** Fixed Azure Redis with AKS Workload Identity and a client ID, so every worker sees the same cached keys (#58394) Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)
- Routing and fallbacks:** Added `silent_model` mirroring for `/v1/messages` and `/v1/responses`, not only `/v1/chat/completions` (#57357)
- Routing and fallbacks:** Fixed `silent_model` mirrors dropping the primary deployment's `store: false` (#58119)
- Cost tracking and pricing:** Changed spend tracking back to the spend queues for Python-served requests, unless `use_spend_logs_ledger: true` (#58604) Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)
- Keys, teams and auth:** Fixed 401 on new virtual keys and startup failures behind transaction poolers like PgBouncer, broken since v1.112.0 (#56466, #58069) Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)
- Deployment:** Changed the proxy to refuse to start when its Rust database pool cannot connect, instead of failing every virtual key (#56427) Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)
- Deployment:** Changed the database pool to give up on a silent connect after 5s, set `database_connect_timeout: 0` for the old wait (#56443) Also in [1.112.7](https://github.com/BerriAI/litellm/releases/tag/v1.112.7)
## 1.113.4

- Update upstream from `1.113.3` to `1.113.4` ([compare](https://github.com/BerriAI/litellm/compare/v1.113.3...v1.113.4))
- Upstream v1.113.4 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.113.4))
- Cost tracking and pricing:** Changed spend ledger delivery to run on one pod at once, and `LITELLM_ACCOUNTING_DELIVERY_ENABLED=false` opts out a pod (#58028, #58244)
- Deployment:** Changed `fips_mode` to follow the build, so the FIPS image always runs it and the `fips_mode` settings are ignored (#58287)
- Deployment:** Improved the FIPS image so session and MCP state tokens are sealed inside the FIPS module (#58189)
## 1.113.3

- Update upstream from `1.111.1` to `1.113.3` ([compare](https://github.com/BerriAI/litellm/compare/v1.111.1...v1.113.3))
- Upstream v1.112.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.112.0))
- Cost tracking and pricing:** Switch queries that use `ProviderName` or `PublisherName` to `ServiceProviderName` (#52105)
- AWS Bedrock:** Move Bedrock use of `supports_prompt_cache_breakpoint` to `supports_bedrock_converse_cache_point` (#52180)
- OpenAI:** Catch `litellm.PermissionDeniedError` for 403 errors instead of `litellm.APIError` (#52179)
- Chat completions:** Remove `previous_response_id` from chat completions and Messages requests (#53038)
- Logging and observability:** Pass the full key alias when filtering spend logs by `key_alias` (#47795)
- Keys, teams and auth:** Update clients that filter spend logs by another user's `user_id` or key, which now get 403 (#52449)
- Other providers:** Set an explicit key on JSON-configured providers that relied on `OPENAI_API_KEY` (#50819)
- Anthropic:** Have an admin opt in before sending client `fallbacks` in `extra_body` (#48373)
- MCP:** Opt in to gateway DCR registration if your upstream rejects the client's redirect address (#53059)
- Deployment:** Set `LITELLM_SALT_KEY` to at least 14 bytes before enabling `fips_mode` (#52099)
- AWS Bedrock:** Raise budgets on keys that call `bedrock/mantle/` in GovCloud if they sit near their limit (#52864)
- Realtime:** Check budgets for Realtime WebRTC callers, since those calls are now billed (#53282, #53548)
- Deployment:** Added a `--control-plane` flag to serve the control plane API from the existing image (#49654, #49655, #49656, #49657, #49658, #49659, #49660, #49661, #49662, #51762)
- Realtime:** Added Azure `gpt-live-1` sessions on `/v1/live/sessions` (#53238)
- Keys, teams and auth:** Added carryover of unused budget into the next period with a cap (#53309)
- Keys, teams and auth:** Added support for signed-in Cursor CLI subscriptions (#52205)
- Routing and fallbacks:** Added opt-in priority queues for async non-streaming chat after upstream 429 or 529 responses (#51892)
- Logging and observability:** Added an OTel span for every failed retry and fallback attempt (#50310)
- Admin UI:** Added app groups with shared budgets and usage in Customer Management (#53232)
- Admin UI:** Fixed SSO login redirecting to `http://` behind TLS termination, broken since v1.108.0 (#52213)
- Vertex AI and Gemini:** Added Meta Muse models on Vertex AI with native Responses routing (#50768)
- Added pricing for `omni-moderation-csam-latest` (#52047)
- Added pricing for OpenAI `gpt-6.2-astra`, `gpt-6.2-sol` and `gpt-6.2-astra-law` (#52316)
- Added `gpt-live-1.1` to the cost map at the published per-minute rate (#52926)
- Fixed Decisions prompt cache fields `prompt_cache_key` and `prompt_cache_options` not reaching OpenAI (#51457)
- Fixed `gpt-4o-transcribe` audio input spend being underreported, now billed at $6.00 per 1M tokens (#52303)
- Fixed `gpt-4o-mini-tts` speech cost missing the audio output tokens OpenAI bills (#52317)
- Fixed SVG authoring tokens in OpenAI image responses never being billed (#52571)
- Fixed uncached system prompts on GPT-6.2 by sending bridged system prompts as input messages (#52599)
- Fixed `max_input_tokens` for `chatgpt/gpt-5.6-sol`, `chatgpt/gpt-5.6-terra` and `chatgpt/gpt-5.6-luna` to 922000 (#52614)
- Fixed 400 on very long system prompts sent with `truncation: auto` through chat-to-Responses translation (#52964)
- Fixed `gpt-6-rosalind` long context and cache write prices being billed 50% too high (#53050)
- Fixed chat and embedding requests failing when the `Authorization` header is omitted, broken since v1.108.1 (#53132)
- Fixed `gpt-4o-mini-tts` spend running 20 to 35 percent above OpenAI's bill (#53150)
- Fixed OpenAI-compatible backend errors dropping `error.param` and nesting the body in `error.message` (#53217)
- Changed upstream 403 on OpenAI-style providers to raise `PermissionDeniedError` without retries (#52179)
- Changed OpenAI 403 `invalid_request_error` responses to raise `PermissionDeniedError` (#53177)
- Added Azure US Government cost map rows for `gpt-5.6`, `gpt-4.1`, `gpt-4o` and `ada-002` (#52135)
- Added pricing for Azure `gpt-6.2-astra`, `gpt-6.2-sol` and `azure_ai/Microsoft-Decision-1.1` (#52293)
- Added `azure_ai/kimi-k3.1-pro` pricing so calls are no longer tracked at $0 (#52873)
- Fixed pass-through `GET` and `DELETE` without a body sending `{}` upstream and returning 400 (#50833)
- Fixed Azure Responses models losing `phase` on replay and streamed text deltas missing `phase` (#51059)
- Fixed Azure Document Intelligence OCR ignoring `extra_body` options like `pages` and `outputContentFormat` (#51102)
- Fixed chat and Messages failing with 400, 401 or 404 on Foundry project and `/openai/v1` base URLs (#51144)
- Fixed `reasoning_effort` being rejected or dropped on Azure AI DeepSeek V4 Flash and Pro (#51775)
- Fixed unclosed session warnings after Azure and base64 embedding clients are evicted from the cache (#52266)
- Fixed Compact failing with 500 on a Foundry model router by calling Azure Responses natively (#52474)
- Fixed Azure AI Foundry GPT-5 Chat receiving the legacy token field instead of `max_completion_tokens` (#52680)
- Fixed `azure_ai/` chat and embeddings returning 404 on Azure OpenAI resource URLs (#52759)
- Fixed Azure bridged streams emitting chunks with a null `model` (#53126)
- Fixed chat calls on mixed Azure groups reaching batch-only deployments and getting 400 (#53454)
- Changed `azure/gpt-image-1.5` retirement date to 2027-06-16 and set a successor for `azure_ai/Codestral-2501` (#52699)
- Added advisories for repeated observed Anthropic prompt cache misses (#51943, #51973)
- Added forwarding of `diagnostics` on `/v1/messages` to Anthropic (#52969)
- Fixed Anthropic Messages 400 `extra_body: Extra inputs are not permitted` by sending `extra_body` fields at top level (#48373)
- Fixed 401 from the Rust gateway for Anthropic SDK clients that send the key as `X-Api-Key` (#49410)
- Fixed Anthropic and Bedrock failing on history where one tool call's arguments hold several JSON objects (#52216)
- Fixed 400 on `temperature=1` for Claude models that removed sampling params, broken since v1.110.0 (#52341)
- Fixed adaptive thinking being dropped on tool-call follow-up turns when `modify_params` is on (#52615)
- Fixed Responses tool results losing the references needed to load deferred tools (#52977)
- Fixed streams failing when a `data:` line is not a JSON object, across chat, responses and `/v1/messages` (#53393)
- Fixed `/v1/messages` failing under `anthropic-version: 2026-10-21` when `temperature`, `top_p` or `top_k` is set (#53407)
- Changed Claude subscription OAuth usage covered by the seat allowance to log $0, with overage at API rates (#52901)
- Added `us.` and `global.` cost map rows for Daybreak Blue and Daybreak Red (#52122)
- Added pricing for Bedrock Mantle models under `bedrock_mantle/` and `bedrock/mantle/`, fixing Haiku 4.5 cost (#52231)
- Added Bedrock pricing rows for OpenAI GPT-6.2 Astra and GPT-6.2 Sol (#52332)
- Added deprecation dates for GovCloud Mantle Nemotron Nano 12B v2 and 9B v2 (#52552)
- Added per-caller STS session tags and session names for Bedrock `AssumeRole` (#52978)
- Fixed native chat and `/v1/responses` calls ignoring `aws_bedrock_runtime_endpoint` (#50582)
- Fixed Bedrock prefill 400 on Claude 5.x when the last user message is empty (#50701)
- Fixed Bedrock embedding `extra_body` values being ignored in favor of LiteLLM defaults (#51710)
- Fixed `guarded_text` parts in system and assistant messages being dropped on Bedrock (#51776)
- Fixed `bedrock//` on `/v1/messages` ignoring the region, including GovCloud models (#52136)
- Fixed Bedrock passthrough logs missing the prompt, request settings and stream flag (#52146)
- Fixed Bedrock `ca.` inference profiles dropping `reasoning_effort` and logging no cost (#52152)
- Fixed Bedrock Claude prompt caching turning off when `supports_prompt_cache_breakpoint` is false, broken since v1.106.0 (#52180)
- Fixed `bedrock_mantle/openai.gpt-6.2-sol` and `-astra` failing through the proxy (#52359)
- Fixed missing Ultrafast pricing for `bedrock_mantle/openai.gpt-6.2-astra` and aligned GPT-6.2 rows with AWS cards (#52464)
- Fixed ConverseStream and native passthrough billing Priority streams at the default tier rate (#52565)
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.113.3))
## 1.111.1

- Update upstream from `1.111.0` to `1.111.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.111.0...v1.111.1))
- Upstream v1.111.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.111.1))
- Cost tracking and pricing:** Fixed failed requests being recorded as zero-cost rows in spend logs and daily usage (#54608) Also in [1.108.21](https://github.com/BerriAI/litellm/releases/tag/v1.108.21)
## 1.111.0

- Update upstream from `1.110.4` to `1.111.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.110.4...v1.111.0))
- Upstream v1.111.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.111.0))
- test(integration): follow cached prepared statements in the held statement relay by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50651
- feat(proxy): add OpenSearch index pass-through with per-key read/write grants by @quietjules in https://github.com/BerriAI/litellm/pull/50573
- test(e2e): repin the Together reasoning replay backend to MiniMax-M3.1-Flash by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50601
- fix(proxy): build plugin session claims from FIPS provider services in fips_mode by @yucheng-berri in https://github.com/BerriAI/litellm/pull/50544
- feat(anthropic): add claude-fable-5-2 and its Claude Platform on AWS mirror by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50715
- feat(cost-map): rolling registry update (Anthropic and Bedrock Fable 5.2, Azure realtime cache, Vertex, Friendli) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50707
- fix(proxy): show committed spend in the remaining budget gauges by @zoveki in https://github.com/BerriAI/litellm/pull/49199
- feat(azure): add azure_ai/claude-fable-5-2 and claude-fable-5-2-fast from the Foundry Claude page by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50723
- build(ui): fail lint on hardcoded English in dashboard JSX by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50593
- fix(prompt_templates): keep moved private helpers importable from common_utils by @zoveki in https://github.com/BerriAI/litellm/pull/50721
- perf(router): look up host step answers by id instead of scanning every candidate by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50704
- feat(cost-map): add Claude Fable 5.2 on Vertex AI and repoint claude-fable-latest by @kerry-berri in https://github.com/BerriAI/litellm/pull/50713
- test(integration): cover claude-fable-5-2 capability flags and prompt-cache pricing on the scripted Anthropic upstream by @kerry-berri in https://github.com/BerriAI/litellm/pull/50722
- fix(cost)!: bill transcriptions by the seconds the provider reports by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/50727
- fix(logging): bill a refused response the router falls back from by @joshua-berri in https://github.com/BerriAI/litellm/pull/50735
- fix(audio): measure duration for PathLike multipart tuple contents by @raunakpandey1 in https://github.com/BerriAI/litellm/pull/49806
- feat(auth): grant access groups through principal attribute rules by @krrish-berri-2 in https://github.com/BerriAI/litellm/pull/50455
- fix(minimax): forward reasoning_effort instead of dropping it by @jeevan1098 in https://github.com/BerriAI/litellm/pull/49583
- fix(ollama_chat): give each streamed tool call its own index by @tedswinyar in https://github.com/BerriAI/litellm/pull/49183
- fix(redis): accept a bare service account email for GCP Memorystore IAM by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/50676
- fix(rust): install the rustls crypto provider at the Python host boundary by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/50502
- feat(cost-map): add GovCloud regional rows for Bedrock Claude Fable 5.2 and Mythos 5.2 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50746
- fix(bedrock): answer 400, not 500, for malformed count-tokens requests by @paveln83 in https://github.com/BerriAI/litellm/pull/50708
- feat(router): let deployments declare a shared encrypted content boundary by @joshua-berri in https://github.com/BerriAI/litellm/pull/50750
- test(integration): cover claude-fable-5-2 capability flags and prompt-cache pricing on Vertex AI and Bedrock Converse by @kerry-berri in https://github.com/BerriAI/litellm/pull/50742
- fix(proxy): fail-closed budget enforcement returns 403 naming /team/member_add for a team user with no membership row by @kerry-berri in https://github.com/BerriAI/litellm/pull/50603
- fix(complexity_router): keep Claude Code subagent and side-request traffic off other agents' tier pins by @joshua-berri in https://github.com/BerriAI/litellm/pull/50741
- test(audio): bill reported transcription seconds for measurable uploads by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50767
- chore(cost-map): add openai gpt-6-cyber long context prices from the pricing page by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50770
- feat(proxy): let a key's logging entry reference a proxy credential by @jesus-berri in https://github.com/BerriAI/litellm/pull/50572
- fix(messages): let proxy /v1/messages requests run on the rust path by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50335
- fix(messages): log native messages success once, after the proxy releases it by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50420
- fix(messages): log native messages request fields like python by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50421
- fix(messages): pass non-message bodies through and refuse non-string headers as bad requests by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50422
- fix(rust): run native async calls through python's async wrapper steps by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50423
- fix(messages): raise native messages failures as python's errors by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50424
- fix(messages): bill a native stream the client abandoned like python by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50425
- fix(messages): write the native unary cache entry after the router stamps it like python by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50426
- test(integration): assert response ids stay scoped to their minting key by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50703
- chore(cost-map): add github_copilot/claude-fable-5.2 from the Copilot models-and-pricing table by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50775
- test(integration): assert team model visibility follows caller scope by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50772
- fix(cost-map): price wandb DeepSeek-V4.1-Flash-1017 from the CoreWeave Forge listing by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50776
- fix(proxy): write SpendLogs failure rows for config-defined pass-through endpoints by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41831
- test(integration): repair tests that merged changes left stale by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50782
- fix(router): merge default metadata under the request's instead of replacing it by @paveln83 in https://github.com/BerriAI/litellm/pull/50700
- fix(anthropic-messages): apply additional_drop_params before the unsupported param checks by @tavren27 in https://github.com/BerriAI/litellm/pull/50753
- fix(router): honor request fallbacks in the mid-stream continuation check by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/50260
- fix(router): let a retry leave a pinned deployment after a retryable failure by @joshua-berri in https://github.com/BerriAI/litellm/pull/50769
- test(integration): drop the empty-string n case from the Gemini long decode test by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50796
- feat(rust): add litellm-s3 crate, AwsCredentialsProvider and cost map fetch by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/50547
- refactor(model-cost): move the cost map inputs, fetch and register_model overlay into Rust by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/50501
- fix(prometheus): record litellm_overhead_latency_metric for streams, stamp plus the proxy's first-chunk work by @kerry-berri in https://github.com/BerriAI/litellm/pull/49920
- fix(accounting): keep delivering spend when another worker's maintenance lock is orphaned by @mateo-berri in https://github.com/BerriAI/litellm/pull/50774
- fix(sso): read the SSO client secret before the refresh-token DB check by @mateo-berri in https://github.com/BerriAI/litellm/pull/50773
- test(integration): expect the 400 for a content-less leading system on Mantle count_tokens after #50708 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50820
- fix(proxy): serve Codex its own Bedrock catalog entries for Bedrock deployments by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/50743
- feat(usage): split customer spend by the key's current team by @kenneth-berri in https://github.com/BerriAI/litellm/pull/50764
- fix(proxy): list images in the Codex catalog only for models known to read them by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/50738
- fix(hosted_vllm): omit empty tools list from chat requests by @krrish-berri-2 in https://github.com/BerriAI/litellm/pull/50812
- feat(proxy): log keys and teams still on the deprecated empty models defaults at boot by @paveln83 in https://github.com/BerriAI/litellm/pull/50720
- fix(router): count a Responses WebSocket turn's tokens before the next turn is admitted by @norkelbyte in https://github.com/BerriAI/litellm/pull/50730
- chore(cost-map): add the openai gpt-image-2 shutdown date from the deprecations page by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50829
- chore(cost-map): add together_ai/elorian-labs/glimpse-1.0 from the Together models API by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50830
- fix(proxy)!: return managed file ids from rag ingest and use team credentials on vector store file routes by @tavren27 in https://github.com/BerriAI/litellm/pull/50459
- test(decisions): ignore Ollama model-info calls in the decoy check by @moe-berri in https://github.com/BerriAI/litellm/pull/50827
- fix(complexity_router): hold the default model for a user_turn ask whose classifier failed by @joshua-berri in https://github.com/BerriAI/litellm/pull/50793
- test: update the spend tests that still expected the pre-ledger accounting queues by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50814
- feat(budgets): add per-model tpm and rpm limit maps to budgets and customers by @kerry-berri in https://github.com/BerriAI/litellm/pull/50797
- fix(ui): keep the credential action menu open when the models page re-renders by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50845
- fix(transcription): stop billing a FLAC with no sample count as 576 trillion seconds by @kerry-berri in https://github.com/BerriAI/litellm/pull/50842
- fix: make scheduled key, user, and team spend resets idempotent by @mateo-berri in https://github.com/BerriAI/litellm/pull/50298
- feat(cost-map): add meta/muse-ember-1.0 with long-context rates from the Meta pricing page by @kerry-berri in https://github.com/BerriAI/litellm/pull/50847
- test(accounting): assert spend is delivered under another leader's maintenance lock by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50843
- fix(proxy): send the whole Codex model catalog to Codex 0.166.0-alpha.1 and newer by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/50736
- fix(proxy): let the OS assign Prisma engine ports by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50850
- fix(ui): keep the request log model cell to one model by @Bytechoreographer in https://github.com/BerriAI/litellm/pull/49619
- test(integration): empty the shared client cache before the tier pin batch test by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50854
- feat(cost-map): rolling registry update (claude-mythos-5-2, Azure Mythos 5.2, Friendli GLM-5.1 date, GovCloud Fable 5.2 token counting) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/50777
- fix(proxy): bill an OpenAI pass-through background response once across repeated reads by @tavren27 in https://github.com/BerriAI/litellm/pull/50841
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.111.0))
## 1.110.4

- Update upstream from `1.110.2` to `1.110.4` ([compare](https://github.com/BerriAI/litellm/compare/v1.110.2...v1.110.4))
- Upstream v1.110.3 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.110.3))
- MCP:** Set `LITELLM_MCP_DCR_GATEWAY_CLIENT=true` to keep automatic gateway-owned registration for new clientless DCR bridges (#53059) Also in [1.108.16](https://github.com/BerriAI/litellm/releases/tag/v1.108.16), [1.109.4](https://github.com/BerriAI/litellm/releases/tag/v1.109.4)
- Batches and files:** Fixed `/gemini` pass-through file get, download and delete skipping the file ownership check `/v1/files` applies (#53171, #53210)
- MCP:** Changed gateway-owned DCR client registration to opt-in, fixing `403 oauth_principal_mismatch` for shared service keys (#53059) Also in [1.108.16](https://github.com/BerriAI/litellm/releases/tag/v1.108.16), [1.109.4](https://github.com/BerriAI/litellm/releases/tag/v1.109.4)
- Routing and fallbacks:** Fixed a complexity-routed request to a model in cooldown failing instead of using that model's fallbacks (#52510)
- Logging and observability:** Fixed `GET /audit` returning 500 after a key or team update, which left the Admin UI Audit Logs page empty, broken since v1.108.0 (#50929, #53305)
- Upstream v1.110.4 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.110.4))
- ci: scan the stable line with OSV and grype after every merge [stable/1.110.x] by @yuneng-berri in https://github.com/BerriAI/litellm/pull/54242
- fix(ui): bump nginx to 1.31.10 and zlib to 1.4-r0 by @ojensen-berri in https://github.com/BerriAI/litellm/pull/54150
- fix(auth): backport #51772 restricted end-user index to stable/1.110.x for v1.110.4 by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/54069
## 1.110.2

- Update upstream from `1.110.1` to `1.110.2` ([compare](https://github.com/BerriAI/litellm/compare/v1.110.1...v1.110.2))
- Upstream v1.110.2 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.110.2))
- Anthropic:** Fixed `temperature=1` returning 400 on Claude models that removed sampling params on Anthropic, Vertex AI and Azure AI, broken since v1.110.0-rc.2 (#52341)
- Responses API:** Fixed streams retrying after output reached the client, which sent duplicate events and billed extra calls (#52461)
- Responses API:** Fixed streams that fail after reasoning output restarting on a fallback group and sending a second response (#52616)
- Caching:** Fixed GPT-6.2 system prompts missing the prompt cache on `/v1/chat/completions` and `/v1/messages` unless `store: false` (#52906) Also in [1.106.12](https://github.com/BerriAI/litellm/releases/tag/v1.106.12), [1.108.13](https://github.com/BerriAI/litellm/releases/tag/v1.108.13), [1.109.3](https://github.com/BerriAI/litellm/releases/tag/v1.109.3)
- Cost tracking and pricing:** Fixed forwarded Anthropic credentials on `/v1/messages` ignoring the deployment's custom prices, broken since v1.109.0 (#52313)
- Keys, teams and auth:** Fixed JWT key mappings without `jwt_issuer` taking 5 minutes to apply when `litellm_jwtauth.issuers` is set, broken since v1.103.0 (#52350) Also in [1.108.13](https://github.com/BerriAI/litellm/releases/tag/v1.108.13), [1.109.3](https://github.com/BerriAI/litellm/releases/tag/v1.109.3)
- Keys, teams and auth:** Fixed `/key/info` letting a key with no user read other userless keys by hash or alias (#52838, #52925) Also in [1.106.12](https://github.com/BerriAI/litellm/releases/tag/v1.106.12), [1.108.13](https://github.com/BerriAI/litellm/releases/tag/v1.108.13), [1.109.3](https://github.com/BerriAI/litellm/releases/tag/v1.109.3)
- Performance:** Fixed memory growth from every finished request staying in memory until a full GC pass, broken since v1.110.0-rc.1 (#51888)
## 1.110.1

- Update upstream from `1.110.0` to `1.110.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.110.0...v1.110.1))
- Upstream v1.110.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.110.1))
- OpenAI:** Fixed GPT-6.2 prompt caching for system prompts sent to `/v1/chat/completions` or `/v1/messages` with `store: false` (#52658)
- Deployment:** Changed the UI image to slim nginx, which drops `curl` but keeps `wget` and `nc` (#52595)
- Deployment:** Changed the Docker images to a newer Wolfi base image (#52749)
## 1.110.0

- Update upstream from `v1.109.1` to `1.110.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.109.1...v1.110.0))
- Upstream v1.110.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.110.0))
- fix(gemini)!: answer 400 for an unsupported chat audio format, drop it under drop_params by @paveln83 in https://github.com/BerriAI/litellm/pull/49423
- fix(router): keep encrypted reasoning when a fallback hops between same-key deployments with no api_base by @tessellark in https://github.com/BerriAI/litellm/pull/49396
- fix(anthropic)!: sync the beta header allowlist with what anthropic, vertex_ai, and azure_ai accept by @tavren27 in https://github.com/BerriAI/litellm/pull/49409
- fix(responses): serialize sequence_number on every bridged streaming event by @kaust1495 in https://github.com/BerriAI/litellm/pull/44944
- fix(proxy): make /update/sso_settings a true PATCH and send only changed SSO fields from the UI by @jesus-berri in https://github.com/BerriAI/litellm/pull/49527
- test(integration): fix four flaky integration tests by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49554
- fix(anthropic): stream azure_ai natively on an Azure OpenAI host on /v1/messages by @mika-lt in https://github.com/BerriAI/litellm/pull/49216
- fix(proxy): check the model in every OpenAI websocket passthrough frame by @zoveki in https://github.com/BerriAI/litellm/pull/48979
- fix(proxy): keep provider fields on streamed chat completion chunks by @quietjules in https://github.com/BerriAI/litellm/pull/49398
- fix(providers): trim prompt_cache_breakpoint to what each API takes under drop_params by @tavren27 in https://github.com/BerriAI/litellm/pull/49064
- fix(bedrock): price Web Search on the GPT-5.4 and later Mantle rows and the GovCloud West Mantle rows by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/49687
- fix(model-catalog): declare the tool and Responses token count framing keys by @tavren27 in https://github.com/BerriAI/litellm/pull/49683
- fix(proxy): count the context_management edits /v1/messages applies on every bridged provider by @tessellark in https://github.com/BerriAI/litellm/pull/49234
- fix(fireworks): keep developer items in place for models that accept a later system message by @tessellark in https://github.com/BerriAI/litellm/pull/49399
- fix(databricks): join plain text blocks for non-Claude json_object requests by @zoveki in https://github.com/BerriAI/litellm/pull/49385
- test(integration): repair stale contract fixtures by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49700
- fix(bedrock)!: give Invoke and Mantle Claude the model's own default max_tokens by @zoveki in https://github.com/BerriAI/litellm/pull/49692
- fix(count_tokens): count grok-4-1, grok-4.3 and DeepSeek V4.1 tool requests the way their hosts bill them by @tavren27 in https://github.com/BerriAI/litellm/pull/49074
- fix(cohere): map Cohere v2 finish_reason on non-streaming chat responses by @jesus-berri in https://github.com/BerriAI/litellm/pull/49529
- test(integration): align remaining release qualification checks by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49714
- fix(prometheus): retain deployment attribution on proxy failures by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49717
- test(integration): isolate stranger batch authorization from the batch-cost poller by @mateo-berri in https://github.com/BerriAI/litellm/pull/49522
- fix(mcp): answer 400 for a hosted MCP tool a translated route cannot run, drop it under drop_params by @simonp9 in https://github.com/BerriAI/litellm/pull/48931
- feat(hosted_vllm)!: keep vLLM's stop_reason and token_ids on chat choices and stream chunks by @PrabalParihar in https://github.com/BerriAI/litellm/pull/48393
- feat(proxy)!: honor model_info.max_input_tokens in the Codex catalog for stock models by @tessellark in https://github.com/BerriAI/litellm/pull/49701
- ci: remove workflows whose secrets are dead by @mateo-berri in https://github.com/BerriAI/litellm/pull/49722
- test(integration): repair agent reads and bulk deletion setup by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49719
- test(e2e): share the coding-CLI harness between suites by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/49370
- feat(model_info): add supports_continuation capability flag for Gemini long decode continuation by @jesus-berri in https://github.com/BerriAI/litellm/pull/49500
- fix(spend)!: save streamed /v1/responses spend rows under the encrypted resp_ id the client received by @simonp9 in https://github.com/BerriAI/litellm/pull/49493
- fix(cost): add deepgram/streaming/nova-3-medical and update stale Nova-3 streaming rates by @jesus-berri in https://github.com/BerriAI/litellm/pull/49733
- build(deps): allow huggingface-hub 2.x by @davanstrien in https://github.com/BerriAI/litellm/pull/49056
- fix(proxy): charge budget windows when the cached key or team expired before the request ended by @etiennechabert in https://github.com/BerriAI/litellm/pull/47608
- fix(proxy)!: ignore stored general_settings keys no settings API manages by @paveln83 in https://github.com/BerriAI/litellm/pull/48967
- fix(bedrock): reserve DeepSeek V3.2 output capacity and date GovCloud West Llama 3 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/49732
- test(gemini): assert vertex lists on content chunks by @mateo-berri in https://github.com/BerriAI/litellm/pull/49734
- fix(model-catalog): declare the thinking_on_by_default key by @tavren27 in https://github.com/BerriAI/litellm/pull/49720
- fix(ui): make the off state of switches visible in light theme by @shrey-berri in https://github.com/BerriAI/litellm/pull/49718
- fix(proxy): preserve DB settings during config reload by @mateo-berri in https://github.com/BerriAI/litellm/pull/49735
- refactor(ui): move MCP text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49473
- refactor(ui): move guardrails text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49524
- refactor(ui): move agents and knowledge text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49530
- fix(proxy): log each endpoint's own call type on failed audio, moderation, image, and rerank spend rows by @paveln83 in https://github.com/BerriAI/litellm/pull/49684
- refactor(ui): move admin and settings text onto i18n by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49546
- fix(mcp): answer bare OPTIONS on MCP routes without running LiteLLM auth by @jesus-berri in https://github.com/BerriAI/litellm/pull/49497
- fix(managed_files): keep the upload the managed id encodes when two target models share a deployment by @quietjules in https://github.com/BerriAI/litellm/pull/49420
- test(integration): look up streamed Responses spend rows by the client-facing id by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/49752
- fix(gemini): resend once with the placeholder signature when the other backend rejects a replayed thought signature by @tavren27 in https://github.com/BerriAI/litellm/pull/49697
- fix(vertex_ai)!: map Anthropic context overflow errors by @mgeorgaklis in https://github.com/BerriAI/litellm/pull/36963
- test(e2e): drive the Codex CLI through LiteLLM, command round trip by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/49374
- test(e2e): add Codex file edit, long session and auto-compaction rows through LiteLLM by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/49386
- fix(anthropic_endpoints)!: return Anthropic error envelopes on /v1/messages auth failures by @albertoperdomo2 in https://github.com/BerriAI/litellm/pull/48466
- feat(anthropic): pick the beta allowlist row per deployment and surface input_transformations by @mika-lt in https://github.com/BerriAI/litellm/pull/49689
- fix(bedrock): send native structured output for json_schema on Claude models that cannot force a tool by @tavren27 in https://github.com/BerriAI/litellm/pull/49703
- test(integration): repair release qualification timing and labels by @yuneng-berri in https://github.com/BerriAI/litellm/pull/49737
- fix(tool_choice): accept OpenAI allowed_tools on chat completions and flatten it for the Responses bridge by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/49043
- fix(cost-map): give the bare gpt-4o, gpt-4o-mini, gpt-4.1 and gpt-4.1-mini aliases their 2027-01-14 shutdown date by @zoveki in https://github.com/BerriAI/litellm/pull/49707
- fix(responses)!: authorize and decode comparison response IDs by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/49402
- fix(spend): bill web search interception follow-ups once under the outer request by @mateo-berri in https://github.com/BerriAI/litellm/pull/49762
- fix(vllm): list hosted_vllm wildcard models when the server has no api key by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40066
- feat(decisions): add Parallel AI web-grounded decisions by @devin-gupta in https://github.com/BerriAI/litellm/pull/49188
- test(messages): add rust vs python messages parity characterization suite by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/49610
- fix(messages): make rust messages copy python messages behaviour by @narmstrong-berri in https://github.com/BerriAI/litellm/pull/49611
- feat(videos): serve custom_provider_map BaseVideoConfig providers on /v1/videos by @kerry-berri in https://github.com/BerriAI/litellm/pull/49785
- test(bedrock): assert native structured output when the model rejects forced tools by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/49799
- test(spend): expect the Anthropic budget envelope on a broken messages stream by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/49800
- fix(router)!: scope context fallback precedence to the requested group by @mateo-berri in https://github.com/BerriAI/litellm/pull/49779
- docs: preserve author review when updating PR summaries by @mateo-berri in https://github.com/BerriAI/litellm/pull/49803
- fix(embeddings): honor the caller's timeout on Cohere sync and HuggingFace embedding requests by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/48593
- fix(cost-map): price Mistral Large 4 at its current list price by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/49814
- fix(anthropic): send an https PDF image_url to Claude as a document by @tessellark in https://github.com/BerriAI/litellm/pull/49708
- feat(realtime)!: support latest OpenAI audio models by @emerzon in https://github.com/BerriAI/litellm/pull/35600
- fix(cache_control)!: keep one deployment's prompt-cache opt-in from reaching siblings on the same model by @tessellark in https://github.com/BerriAI/litellm/pull/49685
- fix(bedrock)!: fail a Nova Sonic realtime session whose Bedrock stream drops instead of closing 1000 by @norkelbyte in https://github.com/BerriAI/litellm/pull/49170
- fix(azure_ai): keep azure_ad_token out of the request body by @tavren27 in https://github.com/BerriAI/litellm/pull/49769
- fix(typesafe): mark jev-latest as answering Box questions now that it points to Jev 1.14 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/49835
- fix(proxy): let a config license unlock enterprise settings and spell "environment" right in license errors by @paveln83 in https://github.com/BerriAI/litellm/pull/49745
- fix(logging): keep the caller's call_type when chat completions are bridged to the Responses API by @zoveki in https://github.com/BerriAI/litellm/pull/49710
- fix(anthropic)!: carry prompt_cache_breakpoint to cache_control on chat completions to Claude by @zoveki in https://github.com/BerriAI/litellm/pull/49783
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.110.0))
## 1.109.1-1

- Fix startup crash `ImportError: no pq wrapper available` during database migrations. `wrap-wolfi-python` replaced the RPATH of every shared library in the venv, dropping the `$ORIGIN/../psycopg_binary.libs` entry psycopg-binary needs to load its bundled libpq. It now prepends its paths and keeps the existing RPATH, which also fixes other wheels that bundle their own libraries.
- Build now imports `psycopg` and checks libpq loads, so this kind of breakage fails the image build instead of the add-on at startup.

## 1.109.1

- Update upstream from `v1.109.0` to `v1.109.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.109.0...v1.109.1))
- Upstream v1.109.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.109.1))
- security(proxy): backport #51254 to stable/1.109.x by @shrey-berri in https://github.com/BerriAI/litellm/pull/51264
- chore: bump litellm 1.109.0 -> 1.109.1 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/51298
## 1.109.0

- Update upstream from `v1.108.4` to `v1.109.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.108.4...v1.109.0))
- 1.108.5 (LTS) ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.108.5))
- OpenAI:** Fixed keyless workload identity deployments answering 401 on image edits, audio, files, batches and other routes (#50962)
- Other providers:** Fixed `ollama_chat/` streams giving every parallel tool call index 0, so clients ran only the first call (#50718)
- Messages API:** Fixed `/v1/messages` answering 400 for a param listed in the deployment's `additional_drop_params` (#50755)
- Cost tracking and pricing:** Fixed incorrect transcription cost for some FLAC files, which could push a key over its budget (#50860)
- Upstream v1.109.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.109.0))
- fix(prompt-templates): treat initial_prompt_value and final_prompt_value as optional by @mdevhurt1 in https://github.com/BerriAI/litellm/pull/39762
- fix(proxy)!: count prompt-only token_counter requests with the provider when call_endpoint is set by @mateo-berri in https://github.com/BerriAI/litellm/pull/46839
- fix(interactions): keep background interaction bills through crashes, late restarts, and deployment keys by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45743
- fix(proxy)!: honor caller litellm_session_id in spend log session_id by @deepanshupal in https://github.com/BerriAI/litellm/pull/44199
- feat(router): mid-stream fallback continuation for chat completions by @ayushh0110 in https://github.com/BerriAI/litellm/pull/41127
- feat(volcengine): add Doubao-Seedance video generation via the OpenAI /v1/videos surface by @Bytechoreographer in https://github.com/BerriAI/litellm/pull/46156
- fix(realtime)!: keep turn_detection.type when a transcript guardrail disables auto-response by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44939
- fix(budget): hold Redis-less budget spend per key instead of queueing it per request by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/46831
- fix(proxy)!: delete callbacks configured under callbacks or failure_callback by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42740
- feat(ui): turn the Chat UI on by default by @krrish-berri-2 in https://github.com/BerriAI/litellm/pull/46918
- fix(bedrock)!: keep reasoning, thinking blocks and the json_mode finish_reason on fake streams by @mateo-berri in https://github.com/BerriAI/litellm/pull/46863
- test(cost): add tier 1 cost tracking cases for gpt-5.6-terra, gemini-4-argon and gemini-3.1-pro-preview by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/46931
- fix(responses): log and bill every round of non-stream MCP auto-execute by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43667
- fix(count_tokens): apply context_management edits in the Gemini /v1/messages/count_tokens count by @mateo-berri in https://github.com/BerriAI/litellm/pull/46843
- test(cost): bill vertex gemini-3.8-flash reasoning tokens at the reasoning price by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/46939
- fix(proxy): streaming responses hand the event loop back every 50 ms instead of holding it for the whole buffered stream by @klu-berri in https://github.com/BerriAI/litellm/pull/46925
- test(perf): cap every awaited Postgres statement at 0.5 calls per request by @klu-berri in https://github.com/BerriAI/litellm/pull/46944
- feat(mcp): accept an ID-JAG as an RFC 7523 jwt-bearer grant on the gateway token endpoint by @yassin-berriai in https://github.com/BerriAI/litellm/pull/46748
- feat(sso): capture the IdP id_token on Microsoft and Google logins for oauth2_id_jag by @yassin-berriai in https://github.com/BerriAI/litellm/pull/46747
- feat(sso): retain the SAML assertion at login as the saml2 subject token for oauth2_id_jag by @yassin-berriai in https://github.com/BerriAI/litellm/pull/46745
- test(rust-bridge): relocate dispatch tests to the Rust test suite by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/46926
- fix(tests): drain SDK logging before restoring callbacks by @klu-berri in https://github.com/BerriAI/litellm/pull/46924
- test(integration): remove BUG skip for 1 test that passes on main by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/46937
- test(perf): cap every background Postgres statement at 0.9 calls per request by @klu-berri in https://github.com/BerriAI/litellm/pull/46957
- fix(rust): forward Anthropic headers to DeepSeek by @mateo-berri in https://github.com/BerriAI/litellm/pull/46959
- test(cost): rekey vertex gemini, add bedrock mantle gpt and claude-opus-5-5, drop suite-only price fields by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/46962
- fix(openai)!: route gpt-transcribe to GPT audio transcription config by @irvallensar in https://github.com/BerriAI/litellm/pull/44021
- feat(ui): add the 1 hour cache write cost to the add model and model edit forms by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/46830
- fix(proxy): report in-memory spend queue size by @mateo-berri in https://github.com/BerriAI/litellm/pull/46956
- fix(bedrock): drop dangerous-tool-use beta without safeguards by @axelray-dev in https://github.com/BerriAI/litellm/pull/44471
- feat(cost-map): add together_ai reflection/Beam-1.0-501B-A23B by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/46964
- feat(ui): redesign the playground chat around a single composer and inspector by @yuneng-berri in https://github.com/BerriAI/litellm/pull/46934
- build(deps): bump claude-agent-sdk to 0.2.165 to unblock osv-scan by @yuneng-berri in https://github.com/BerriAI/litellm/pull/46971
- fix(proxy): keep a retried /v1/messages stream's spend log by logging the superseded attempt as a failure by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45136
- fix(mcp): stop proxy-started legacy listeners from consuming server rpm by @yuneng-berri in https://github.com/BerriAI/litellm/pull/46968
- fix(proxy): give /team/delete transactions a 30s timeout by @yuneng-berri in https://github.com/BerriAI/litellm/pull/46979
- feat(ui): add Authorization URL, Token URL and Scopes fields for OAuth Delegate and True Passthrough MCP servers by @yassin-berriai in https://github.com/BerriAI/litellm/pull/46941
- fix(guardrails): accept Gemini tools in generic_guardrail_api, add opt-in forward_messages_as_sent, name the error type on fail-open by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/46338
- docs(agents): keep directory rules in nested AGENTS.md and pin integration tests to CircleCI by @mateo-berri in https://github.com/BerriAI/litellm/pull/46796
- fix(proxy)!: answer 400 for malformed tools on count_tokens instead of crashing by @mateo-berri in https://github.com/BerriAI/litellm/pull/46583
- fix(sso): concurrent first sign-ins land on the winner's account, worker-kill test stops waiting on the reap by @mateo-berri in https://github.com/BerriAI/litellm/pull/46855
- fix(bedrock): backfill Priority and Batch prices from the AWS offer index by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/46987
- feat(cost-map): add baseten and nebius rows for Reflection Beam 1.0 by @kerry-berri in https://github.com/BerriAI/litellm/pull/46991
- fix(cost): bill bridged /v1/messages Responses replies like native /v1/responses for reasoning tokens and service tier by @yuneng-berri in https://github.com/BerriAI/litellm/pull/46975
- fix(providers): route Azure Responses past dated api versions, count Grok reasoning tokens on azure_ai, refresh provider sets after register_model, fix gpt-6.1-sol Azure rows by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/46377
- feat(openai)!: honor per-deployment workload identity on non-chat routes by @mateo-berri in https://github.com/BerriAI/litellm/pull/39966
- refactor(ui): validate model edit prices in the zod schema by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/46978
- fix(bedrock): set supports_none_reasoning_effort on gpt-6-sol and gpt-6-luna by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/47000
- test(integration): fix seven CircleCI integration tests that race or assume a worker spread by @yuneng-berri in https://github.com/BerriAI/litellm/pull/47001
- test(e2e): fix MCP tool search hit matching and the retired Bedrock image model by @yuneng-berri in https://github.com/BerriAI/litellm/pull/46998
- test(ui): wait for the logout redirect before visiting a protected page by @yuneng-berri in https://github.com/BerriAI/litellm/pull/47008
- feat(cost-map): support s3:// URIs for LITELLM_MODEL_COST_MAP_URL by @klu-berri in https://github.com/BerriAI/litellm/pull/46972
- feat(ui): shareable URL state for usage views and users-to-usage deeplinks by @jesus-berri in https://github.com/BerriAI/litellm/pull/43425
- fix(azure_ai): bill Grok reasoning tokens whatever the deployment is named by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/46969
- fix(ui): preserve key settings drafts during background refreshes by @yuneng-berri in https://github.com/BerriAI/litellm/pull/41350
- fix(openai_like)!: surface provider response headers on non-streaming chat completions by @jesus-berri in https://github.com/BerriAI/litellm/pull/46928
- fix(bedrock)!: block realtime replay after an input-first start and reject malformed Nova Sonic session settings by @mateo-berri in https://github.com/BerriAI/litellm/pull/46936
- fix(logging): stop the spend metadata merge from walking a dict the logging thread writes to by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/46044
- docs(cost): rewrite stale completion_cost docstring by @klu-berri in https://github.com/BerriAI/litellm/pull/47022
- fix(openai): send chat completions through client.post so the SDK's per-message param transform stops holding the event loop by @klu-berri in https://github.com/BerriAI/litellm/pull/46967
- feat: add Nace Drex decisions provider by @joshua-berri in https://github.com/BerriAI/litellm/pull/46523
- test(integration): expect a pre-token invalid prompt on a bridged stream to fall back by @yuneng-berri in https://github.com/BerriAI/litellm/pull/47020
- test(e2e): repair fallback management test for config-owned fallbacks by @yuneng-berri in https://github.com/BerriAI/litellm/pull/47023
- fix(proxy): keep the OIDC login refresh token as the ID-JAG subject when the SSO client is the ID-JAG client by @yassin-berriai in https://github.com/BerriAI/litellm/pull/47004
- test(e2e): assert the Vertex cache-creation billing contract in the prompt caching test by @yuneng-berri in https://github.com/BerriAI/litellm/pull/47027
- build(docker): cache the Rust extension build in its own stage by @mateo-berri in https://github.com/BerriAI/litellm/pull/47033
- fix(proxy): unset DB environment variables removed from the row on every worker by row revision by @mateo-berri in https://github.com/BerriAI/litellm/pull/46709
- ci(cost map): classify token_count_model as an object key in the schema generator by @mateo-berri in https://github.com/BerriAI/litellm/pull/47057
- fix(bedrock): use native structured output on Haiku 5.5 and Sonnet 5.5, and fix Fable 5 and Sonnet 4.6 schema 400s by @mateo-berri in https://github.com/BerriAI/litellm/pull/46870
- fix(mcp): log upstream exchange when an MCP health check fails by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44125
- perf(cli): start lite without initializing the litellm SDK by @mateo-berri in https://github.com/BerriAI/litellm/pull/46803
- fix(prometheus): set the remaining rate-limit gauges from decimal headers again by @mateo-berri in https://github.com/BerriAI/litellm/pull/47039
- ci(cost map): remove the generated model prices JSON schema by @mateo-berri in https://github.com/BerriAI/litellm/pull/47064
- test(integration): write worker configs beside test-supplied configs by @yuneng-berri in https://github.com/BerriAI/litellm/pull/47066
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.109.0))
## 1.108.4

- Update upstream from `v1.108.3` to `v1.108.4` ([compare](https://github.com/BerriAI/litellm/compare/v1.108.3...v1.108.4))
- 1.108.4 (LTS) ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.108.4))
- AWS Bedrock:** Fixed 400s from GLM, GPT-6 Luna and Nova 2 on Bedrock when the conversation carries Claude's signed thinking (#50399)
- AWS Bedrock:** Changed `/bedrock` pass-through routes to enforce the model's `guardrailConfig` over any guardrail the caller sends (#47429)
- Vertex AI and Gemini:** Fixed Vertex AI Claude batches failing with 404 at create (#50365)
- Messages API:** Fixed `chatgpt/` models on `/v1/messages` dropping encrypted reasoning between turns (#50456)
- Messages API:** Fixed `/v1/messages` to OpenAI sending `background: true` upstream, which billed full runs that came back empty (#50462)
- Embeddings, images and audio:** Fixed `/v1/videos` polls failing with per-model keys or hitting the wrong provider account with a 404 (#44614)
- Routing and fallbacks:** Fixed team keys being served by a proxy-wide wildcard instead of the team's own BYOK wildcard deployment (#48490)
- SDK:** Fixed `completion()`, `responses()` and `messages` with tools failing with `No module named 'mcp'` on a base install, broken since v1.106.0 (#45961)
## 1.108.3

- Update upstream from `v1.108.2` to `v1.108.3` ([compare](https://github.com/BerriAI/litellm/compare/v1.108.2...v1.108.3))
- 1.108.3 (LTS) ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.108.3))
- AWS Bedrock:** Fixed every request failing on a Bedrock deployment with `api_base: ""`, which answered 500 or 400 (#50449)
- MCP:** Fixed tool results over 1 MiB failing with `SSE stream ended without a response`, broken since v1.103.0 (#47034)
- Guardrails:** Fixed model-level `post_call` guardrails checking each response twice and calling the moderation provider twice (#50463)
## 1.108.2

- Update upstream from `v1.108.1` to `v1.108.2` ([compare](https://github.com/BerriAI/litellm/compare/v1.108.1...v1.108.2))
- 1.108.2 (LTS) ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.108.2))
- OpenAI:** Fixed `openai/` deployments with an empty `api_key` sending `OPENAI_ADMIN_KEY` as the bearer token (#50218)
- AWS Bedrock:** Fixed Converse `service_tier` so unsupported tiers answer 400 and `reserved`, `auto` and `standard_only` are honored (#50360)
- AWS Bedrock:** Fixed Invoke dropping the `per-turn-control-2026-07-01` beta on Claude 4.5 and newer (#50362)
- Vertex AI and Gemini:** Fixed chirp text-to-speech ignoring `vertex_location`, so US and EU deployments call their multi-region host (#50392)
- Chat completions:** Fixed `response_format: json_object` on `openai/responses/*` and `azure/responses/*` answering 400 about the word json (#50267)
- Chat completions:** Fixed base64 PDFs sent to Claude as `image_url` answering 400, and Bedrock JSON schema calls dropping thinking (#50280)
- Responses API:** Fixed `/v1/responses/compact` returning 500 when a `during_call` guardrail is on by default (#50274)
- Embeddings, images and audio:** Fixed audio transcription errors echoing the full provider reply, transcript included, to clients and logs (#50325)
- MCP:** Changed hosted MCP tools that a translated route cannot run to return a clear 400, or be dropped with `drop_params` (#50348)
- Routing and fallbacks:** Fixed groups that accept unmatched tags rejecting requests after affinity or cooldown filtering (#48470)
- Routing and fallbacks:** Fixed prompt caching routing not pinning follow-ups to one deployment when `turn_off_message_logging` is on (#50276)
- Cost tracking and pricing:** Fixed spend rows being dropped and valid keys getting 401 while Postgres restarts or shuts down (#50132)
## 1.108.1

- Update upstream from `v1.108.0` to `v1.108.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.108.0...v1.108.1))
- Upstream v1.108.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.108.1))
- ci: run the OSV scan and unit tests on stable, rc and lts branches (#50086) [backport lts/1.108.x] by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50088
- test: fix stale unit tests on 1.108 LTS by @yuneng-berri in https://github.com/BerriAI/litellm/pull/50091
- fix(backport): backport 21 main fixes plus 2 prerequisites to lts/1.108.x for v1.108.1 by @kerry-berri in https://github.com/BerriAI/litellm/pull/50136
- fix(passthrough): skip team deployments when picking proxy-wide pass-through credentials on lts/1.108.x by @kerry-berri in https://github.com/BerriAI/litellm/pull/50217
## 1.108.0

- Update upstream from `v1.106.6` to `v1.108.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.106.6...v1.108.0))
- Upstream v1.106.7 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.106.7))
- Lens:** If your Helm values set `lensWorker.enabled`, remove it before upgrading so the chart renders (#49173)
- Embeddings, images and audio:** Added `/v1/videos` support for custom providers registered in `custom_provider_map` (#49802)
- Lens:** Moved the Lens beta out of the proxy package and Helm charts (#49173)
- Upstream v1.108.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.108.0))
- fix(a2a): normalize agent card protocolBinding casing before transport match by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37917
- fix(interactions): track cost and spend for Google Interactions API requests by @mateo-berri in https://github.com/BerriAI/litellm/pull/33310
- fix(bedrock): stop emitting an empty assistant delta after the finish_reason chunk by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36806
- fix(anthropic): reconcile enum with declared type in output_format schema by @dkindlund in https://github.com/BerriAI/litellm/pull/37882
- feat(azure_ai): support entra id / oauth auth on every azure ai foundry route by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/35415
- fix(ui): boot the UI image as an arbitrary uid by anchoring nginx writes under /tmp by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37982
- fix(proxy): parse form-encoded video edit/extension bodies after auth by @Souravrajvi0 in https://github.com/BerriAI/litellm/pull/36513
- fix(anthropic): keep legacy thinking budget_tokens on Claude 4.6 models on /v1/messages by @mateo-berri in https://github.com/BerriAI/litellm/pull/38108
- fix(utils): make prompt_token_calculator count claude models again by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38130
- fix(proxy): keep every value of a repeated form key, and gate the tests that hid it by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/37908
- fix(health): apply model_info.health_check_params to health check probes by @mateo-berri in https://github.com/BerriAI/litellm/pull/38101
- fix(runwayml): route every generation endpoint and fix video cost tracking by @mateo-berri in https://github.com/BerriAI/litellm/pull/38115
- fix(passthrough): attribute spend and release budget reservation on router-model /vllm and /azure routes by @mateo-berri in https://github.com/BerriAI/litellm/pull/38111
- fix: match OpenAI SDK wire format on image/video routes by @mateo-berri in https://github.com/BerriAI/litellm/pull/38104
- fix(ci): give three unit shards a job deadline that outlasts their pytest budget by @tin-berri in https://github.com/BerriAI/litellm/pull/38139
- feat(ui): add Gemini Family auto-router preset by @tin-berri in https://github.com/BerriAI/litellm/pull/38138
- fix(logging_worker): carry queued tasks across event-loop change instead of dropping them by @mateo-berri in https://github.com/BerriAI/litellm/pull/38144
- feat(proxy): enforce vector-store upload security controls on /v1/rag/ingest by @mateo-berri in https://github.com/BerriAI/litellm/pull/38135
- test(e2e): pin require_managed_files enforcement behind a marker-gated stack phase by @mateo-berri in https://github.com/BerriAI/litellm/pull/38117
- refactor(ui): move the dashboard onto class-variance-authority by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38125
- refactor(utils)!: delete prompt_token_calculator by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38132
- fix(auto-router): list configured auto-routers in the usage picker before they have traffic by @tin-berri in https://github.com/BerriAI/litellm/pull/38129
- refactor(ui): install the shadcn field primitive by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38126
- fix(complexity_router): keep both ends of a clipped classifier context turn by @tin-berri in https://github.com/BerriAI/litellm/pull/38141
- fix(ci): ignore-list recursive form-field flatteners in recursive_detector by @mateo-berri in https://github.com/BerriAI/litellm/pull/38149
- fix(passthrough): stop leaking the caller's virtual key on credential-less Vertex passthrough by @mateo-berri in https://github.com/BerriAI/litellm/pull/38114
- fix(router): stop copying forwarded credentials into retry breadcrumbs by @mateo-berri in https://github.com/BerriAI/litellm/pull/38133
- feat(e2e): record and replay streamed provider responses chunk-for-chunk by @mateo-berri in https://github.com/BerriAI/litellm/pull/38136
- fix: tolerate stream chunks without a choices key in stream_chunk_builder by @AkshaySasi in https://github.com/BerriAI/litellm/pull/34382
- fix(files): decode x-litellm-model encoded file_id in chat + responses by @hclsys in https://github.com/BerriAI/litellm/pull/29832
- fix(videos): forward uploaded source file on /v1/videos/edits to the provider by @mateo-berri in https://github.com/BerriAI/litellm/pull/38155
- fix(s3_v2): percent-encode object keys once so signed and sent URLs match by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38005
- feat(ui): add error-code drilldown for failed requests on caching page by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38156
- feat(search): add Grounding with Bing Search (bing_grounding) as a search provider by @mateo-berri in https://github.com/BerriAI/litellm/pull/38119
- ci: ban row-rewriting DML from prisma migrations by @yucheng-berri in https://github.com/BerriAI/litellm/pull/37899
- fix(langsmith): keep root-run ids self-consistent so batch ingest stops rejecting header-tagged requests by @yucheng-berri in https://github.com/BerriAI/litellm/pull/38116
- ci(e2e): record the e2e suite weekly and replay it on weekdays with zero egress by @mateo-berri in https://github.com/BerriAI/litellm/pull/38163
- chore(codeowners): unown ui container plumbing and generated files by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38124
- fix(logging): skip parsing redacted tool call arguments by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38169
- feat(complexity_router): bound the classifier context block, not each turn in it by @tin-berri in https://github.com/BerriAI/litellm/pull/38145
- fix(http_handler): dispose aiohttp session when AsyncHTTPHandler is finalized without a running loop by @anmolg1997 in https://github.com/BerriAI/litellm/pull/36670
- fix(proxy): reset a stuck team member's budget by @yassin-berriai in https://github.com/BerriAI/litellm/pull/37971
- fix(anthropic/bedrock): request summarized adaptive thinking for reasoning_effort and use provider thinking token counts by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37979
- fix(completion_extras): forward reasoning_effort=max through the Responses API bridge by @mateo-berri in https://github.com/BerriAI/litellm/pull/38222
- feat(vertex_ai): add native Vertex AI Interactions API support by @mateo-berri in https://github.com/BerriAI/litellm/pull/38229
- test(mcp): drain the logging worker after each test so queued callbacks cannot leak into the next test by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38228
- fix(ui): forward OAuth issuer/authorization/token/registration URLs from the MCP server edit form by @yassin-berriai in https://github.com/BerriAI/litellm/pull/38154
- fix(together_ai): default endpoints to api.together.ai instead of api.together.xyz by @mateo-berri in https://github.com/BerriAI/litellm/pull/38233
- fix(bedrock_mantle): register a Bedrock runtime passthrough config so /bedrock/model//invoke works by @mateo-berri in https://github.com/BerriAI/litellm/pull/38231
- fix(router): resolve provider from api_base in deployment validation and acompletion by @mateo-berri in https://github.com/BerriAI/litellm/pull/38235
- fix(model_prices): raise bedrock_mantle gpt-5.6 max_input_tokens to Mantle's enforced 1050000 by @mateo-berri in https://github.com/BerriAI/litellm/pull/38225
- fix(bedrock_mantle): normalize Codex input item types Mantle rejects by @mateo-berri in https://github.com/BerriAI/litellm/pull/38227
- fix(proxy): store the actual selected model in spend logs for Azure Model Router by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37770
- feat(router): per-group supported reasoning efforts with the max level by @tin-berri in https://github.com/BerriAI/litellm/pull/37897
- fix(proxy): stop expected 4xx responses from saturating worker CPU on failure logging by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38102
- fix(caching): use upstream RedisCluster on redis-py with per-connection recovery by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38171
- perf(auth): drop guaranteed-miss internal-cache Redis read from team object lookup by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38073
- fix(together_ai): route chat completions through a dedicated TogetherAIChatConfig by @mateo-berri in https://github.com/BerriAI/litellm/pull/38248
- fix(ui): read reasoning tokens from Responses API output_tokens_details by @yassin-berriai in https://github.com/BerriAI/litellm/pull/37952
- fix(dashboard): don't show a stale provider prompt-cache chip on a response-cache hit by @yassin-berriai in https://github.com/BerriAI/litellm/pull/37951
- fix(ui): render tag-based guardrail mode instead of crashing the guardrails page by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37493
- fix(scim): return user_id as Group members[].value on transformed group responses by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38161
- fix(scim): preserve existing team memberships when POST /Users adoption carries no groups by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38166
- fix(router): support mid-stream fallback for anthropic_messages route type by @yassin-berriai in https://github.com/BerriAI/litellm/pull/38153
- fix(auth): support wildcard prefixes in jwt team_allowed_routes by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37756
- feat(models): add missing Together AI serverless models to the cost map by @mateo-berri in https://github.com/BerriAI/litellm/pull/38230
- fix(cerebras)!: add max_retries and extra_headers to get_supported_openai_params by @deepanshululla in https://github.com/BerriAI/litellm/pull/36601
- fix(anthropic): translate tool_result document blocks in the /v1/messages bridge by @mateo-berri in https://github.com/BerriAI/litellm/pull/38251
- fix(team): serialize member_add, member_delete, and delete under the team's advisory lock by @yassin-berriai in https://github.com/BerriAI/litellm/pull/37969
- docs(pr-template): split Caveats bullets into severity tiers and call for plain engineering language by @mateo-berri in https://github.com/BerriAI/litellm/pull/38252
- fix(anthropic): carry tool_result document blocks through the /v1/messages responses bridge by @mateo-berri in https://github.com/BerriAI/litellm/pull/38261
- fix(together_ai): pass tools through for models missing from the registry by @mateo-berri in https://github.com/BerriAI/litellm/pull/38265
- fix(anthropic): carry user-content document blocks through the /v1/messages responses bridge by @mateo-berri in https://github.com/BerriAI/litellm/pull/38267
- fix(rerank): emit latency and cost headers on /rerank by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/35419
- perf(streaming): add shared JSONFragmentAccumulator for Vertex and Anthropic by @deepanshululla in https://github.com/BerriAI/litellm/pull/36610
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.108.0))
## 1.106.6

- Update upstream from `v1.106.5` to `v1.106.6` ([compare](https://github.com/BerriAI/litellm/compare/v1.106.5...v1.106.6))
- Upstream v1.106.6 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.106.6))
- fix(proxy): backport #46712 gzip scoping and off-loop compression to stable/1.106.x for v1.106.6 by @kerry-berri in https://github.com/BerriAI/litellm/pull/48680
## 1.106.5

- Update upstream from `v1.106.4` to `v1.106.5` ([compare](https://github.com/BerriAI/litellm/compare/v1.106.4...v1.106.5))
- Upstream v1.106.5 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.106.5))
- Logging and observability:** Changed failure logs for rejected requests to keep only core request fields, `tags` and guardrail details (#48599) Also in [1.103.10](https://github.com/BerriAI/litellm/releases/tag/v1.103.10), [1.104.8](https://github.com/BerriAI/litellm/releases/tag/v1.104.8), [1.105.6](https://github.com/BerriAI/litellm/releases/tag/v1.105.6)
- Logging and observability:** Changed the GCS logger to use the bucket and credentials configured on the proxy (#48599) Also in [1.103.10](https://github.com/BerriAI/litellm/releases/tag/v1.103.10), [1.104.8](https://github.com/BerriAI/litellm/releases/tag/v1.104.8), [1.105.6](https://github.com/BerriAI/litellm/releases/tag/v1.105.6)
## 1.106.4

- Update upstream from `v1.106.3` to `v1.106.4` ([compare](https://github.com/BerriAI/litellm/compare/v1.106.3...v1.106.4))
- Upstream v1.106.4 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.106.4))
- Deployment:** Fixed the proxy sometimes exiting on startup with an `ImportError` when it cannot reach the remote model cost map, broken since v1.104.0 (#46711) Also in [1.104.7](https://github.com/BerriAI/litellm/releases/tag/v1.104.7), [1.105.5](https://github.com/BerriAI/litellm/releases/tag/v1.105.5)
- Deployment:** Fixed image scans flagging brotli 1.2.0, the emSign ECC Root CA - G3 and unused lockfile packages (#48283, #48300)
## 1.106.3

- Update upstream from `v1.106.2` to `v1.106.3` ([compare](https://github.com/BerriAI/litellm/compare/v1.106.2...v1.106.3))
- Upstream v1.106.3 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.106.3))
- Deployment:** Verify image signatures with the `cosign.pub` from commit `e82a3c6`, the previous key no longer matches (#48103) Also in [1.103.8](https://github.com/BerriAI/litellm/releases/tag/v1.103.8), [1.104.6](https://github.com/BerriAI/litellm/releases/tag/v1.104.6), [1.105.4](https://github.com/BerriAI/litellm/releases/tag/v1.105.4)
- Deployment:** Removed the eMudhra root CA from every certificate bundle the SDK, proxy and Docker images trust (#47670, #47969, #48139) Also in [1.103.8](https://github.com/BerriAI/litellm/releases/tag/v1.103.8), [1.104.6](https://github.com/BerriAI/litellm/releases/tag/v1.104.6), [1.105.4](https://github.com/BerriAI/litellm/releases/tag/v1.105.4)
- Deployment:** Changed the cosign key that signs Docker images and Helm charts to the one from commit `e82a3c6` (#48103) Also in [1.103.8](https://github.com/BerriAI/litellm/releases/tag/v1.103.8), [1.104.6](https://github.com/BerriAI/litellm/releases/tag/v1.104.6), [1.105.4](https://github.com/BerriAI/litellm/releases/tag/v1.105.4)
## 1.106.2

- Update upstream from `v1.106.1` to `v1.106.2` ([compare](https://github.com/BerriAI/litellm/compare/v1.106.1...v1.106.2))
- Upstream v1.106.2 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.106.2))
- fix(count_tokens): backport Bedrock Mantle 404 fallback to stable/1.106.x by @mateo-berri in https://github.com/BerriAI/litellm/pull/47742
- fix(batches)!: backport P0 batch-cost, pricing and translation fixes to stable/1.106.x for v1.106.2 by @mrinal-berri in https://github.com/BerriAI/litellm/pull/47736
- fix(proxy): backport LIT-145 spend and cost fixes to stable/1.106.x for v1.106.2 by @kerry-berri in https://github.com/BerriAI/litellm/pull/47695
## 1.106.1

- Update upstream from `v1.106.0` to `v1.106.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.106.0...v1.106.1))
- Upstream v1.106.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.106.1))
- chore(release): v1.106.1 patch by @yuneng-berri in https://github.com/BerriAI/litellm/pull/47517
## 1.106.0

- Update upstream from `v1.105.1` to `v1.106.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.105.1...v1.106.0))
- Upstream v1.106.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.106.0))
- test(mcp): fire MCP client test deadlines on conditions instead of wall-clock time by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44166
- fix(cost-map): add OpenAI TTS and GPT-5.x deprecation dates by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44175
- fix(tracing): unify ClickHouse storage configuration by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/43941
- feat(docker): one-command quickstart that starts the gateway, Postgres, and the admin UI by @misbahsy in https://github.com/BerriAI/litellm/pull/43673
- fix(lens): simplify the example investigation preview by @moe-berri in https://github.com/BerriAI/litellm/pull/44123
- chore(helm): drop migrationJob values the chart never reads by @Bernedotcom2312 in https://github.com/BerriAI/litellm/pull/42141
- fix(ui): register tencent in the Add Model provider dropdown by @jimaldon in https://github.com/BerriAI/litellm/pull/40924
- test: remove 130 legacy tests owned by stronger unit proofs by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44157
- feat(mcp)!: disable stdio MCP servers by default by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44066
- fix(proxy): exit when DATABASE_URL is set but the Prisma toolchain is missing by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44207
- fix(proxy): preserve lifespan state across all entrypoints by @tin-berri in https://github.com/BerriAI/litellm/pull/44214
- fix(oci): resolve the GenAI endpoint realm from the compartment OCID instead of hardcoding oraclecloud.com by @fede-kamel in https://github.com/BerriAI/litellm/pull/43180
- fix(chatgpt): preserve requested service tier in Responses calls by @SteffanWolter in https://github.com/BerriAI/litellm/pull/40108
- fix(ui): leave unset callback select params out of the save payload by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44213
- fix(proxy-extras): hand libpq a root cert, not Prisma's sslcert, when the migration job builds indexes by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44203
- feat: add Laya gateway and OSS classifier providers by @tin-berri in https://github.com/BerriAI/litellm/pull/43626
- fix(auto-router): count usage savings by selected UTC request day by @tin-berri in https://github.com/BerriAI/litellm/pull/44115
- fix(lens): preserve framework agent names and GenAI message content by @moe-berri in https://github.com/BerriAI/litellm/pull/44218
- feat(jwt): auto_register_map_existing_key maps JWT to the user's existing virtual key by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42375
- feat(ui): select Laya for OSS classification by @tin-berri in https://github.com/BerriAI/litellm/pull/43768
- fix(otel): tolerate non-dict callback_settings.otel and ignore bare EXCLUDED_SERVICES env by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44086
- fix(proxy): carry key, team and project tags into pass-through spend logs by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42662
- feat(ui): add System One (Jev) tab to the playground by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44043
- chore: bump litellm-proxy-extras 0.4.104 -> 0.4.105 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44234
- chore(prices): add xAI grok-voice-transcribe-1.0 deprecation date by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44237
- fix(exa): fall back to highlights/summary when text is missing by @wakqasahmed in https://github.com/BerriAI/litellm/pull/42213
- fix(scim): apply path-less group PATCH ops instead of storing them under an empty metadata key by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43978
- fix(lens): run investigations with configured wildcard models by @moe-berri in https://github.com/BerriAI/litellm/pull/44233
- fix(ui): shrink the sidebar logo so it stops outweighing page titles by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44247
- feat(tracing): support claude agent sdk traces with agent name, logo and chat content by @ishaan-berri in https://github.com/BerriAI/litellm/pull/44248
- fix(ui): make model leaderboard chart bars wide and readable by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44249
- test: repair stale and polluting tests red on scheduled main CI by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44229
- feat(traces): type queries and align read access with log visibility by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/44228
- chore(ui): untrack tsconfig.tsbuildinfo and gitignore *.tsbuildinfo by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44261
- refactor(mcp): extract upstream preparation and support modern clients by @joshua-berri in https://github.com/BerriAI/litellm/pull/44232
- fix(lens): default to traces and reopen span details by @moe-berri in https://github.com/BerriAI/litellm/pull/44260
- fix(bedrock): surface unrecognized converse-stream event frames instead of an empty turn by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44112
- perf(proxy): batch daily model usage writes instead of upserting per request by @ishaan-berri in https://github.com/BerriAI/litellm/pull/44243
- test(integration): opt the config pass-through spend-log case into auth by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44265
- test: fix three order-dependent and timing-flaky tests by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44271
- fix(ui): make the Lens traces refresh button always clickable by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44252
- feat(lens): add sample previews and improve setup and worker feedback by @moe-berri in https://github.com/BerriAI/litellm/pull/44268
- chore(openrouter): sync prices, limits and deprecation dates from the models API by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44287
- refactor(traces): type the ClickHouse query help response by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44285
- fix(proxy): stop queued registry read-throughs spending the resync budget by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44277
- feat(lens): show investigation progress as one staged bar with time left by @ishaan-berri in https://github.com/BerriAI/litellm/pull/44301
- refactor(ui): compose dashboard pages with shared layouts by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44306
- fix(proxy): share ownership permissions for spend logs and traces by @yujonglee-berri in https://github.com/BerriAI/litellm/pull/44239
- fix(proxy-extras): retry P3009 when a peer already recovered the named migration row by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44283
- fix(bedrock): price amazon nova 2 pro preview at the standard tier by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/44302
- feat: add Bespoke Nimble gateway and OSS classifier support by @tin-berri in https://github.com/BerriAI/litellm/pull/44246
- fix(anthropic): stop repeating streamed thinking text in the signature chunk by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44127
- fix(responses): drop bridge-minted reasoning items from OpenAI replays by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44132
- feat(bedrock): drop lookaround regex patterns from tool schemas for Converse models that reject them by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44138
- feat(bedrock): serve gpt-5.6+ chat completions natively by default, with chat_completions/ opt-in for gpt-oss and grok by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44307
- feat(lens): issue briefs with problem, user goal, outcome and test cases by @ishaan-berri in https://github.com/BerriAI/litellm/pull/44311
- fix(responses): keep gpt-5.4/5.5 tool calls on chat and merge bridged tool calls into one choice by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44295
- fix(cost): price rule-only model names at the deployment's rate by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44144
- fix(auto-router): attribute router-day savings without spend logs or a session by @tin-berri in https://github.com/BerriAI/litellm/pull/44226
- test(integration): let run.py select cells by pytest node id by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44319
- fix(bedrock): honor unsupported reasoning effort levels for OpenAI GPT models by @Aasif-Multani in https://github.com/BerriAI/litellm/pull/44183
- feat(lens): add preset watch-for checks to investigation setup by @ishaan-berri in https://github.com/BerriAI/litellm/pull/44313
- fix(proxy): use OpenAI workload identity federation tokens on /openai_passthrough by @6matt in https://github.com/BerriAI/litellm/pull/44140
- feat(interactions): durable cross-pod settlement for background interaction billing by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41955
- fix(streaming): keep the finish_reason of the provider's last content chunk in the logged response by @joeym82956 in https://github.com/BerriAI/litellm/pull/44318
- fix(bedrock): send the anthropic-workspace-id header to Bedrock Mantle by @kohjunhao in https://github.com/BerriAI/litellm/pull/44173
- fix(guardrails): run unified guardrails on /v1/images/edits by @michelligabriele in https://github.com/BerriAI/litellm/pull/44195
- feat(scaleway): add rerank support by @ankit373 in https://github.com/BerriAI/litellm/pull/44160
- fix(vector_stores): return managed file ids from vector store file list by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43800
- fix(proxy): return 4xx instead of 500 for missing required params, invalid pagination and unknown ids by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43787
- fix(guardrails): encrypt guardrail litellm_params secrets at rest by @yucheng-berri in https://github.com/BerriAI/litellm/pull/43627
- fix(search_tools): encrypt search tool litellm_params at rest by @yucheng-berri in https://github.com/BerriAI/litellm/pull/43631
- feat(roi): add GitLab sources and branch cost attribution by @moe-berri in https://github.com/BerriAI/litellm/pull/44324
- fix(model-prices): mark azure us/eu responses-only models as mode responses by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44323
- revert(cost): revert "fix(cost): price rule-only model names at the deployment's rate" (#44144) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44335
- fix(proxy): stamp the client alias on a copy of each streamed chunk so pricing sees the deployment model by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44341
- revert(responses): revert "fix(responses): keep gpt-5.4/5.5 tool calls on chat and merge bridged tool calls into one choice" (#44295) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44344
- refactor(dashboard): migrate to zod 4 and openai 6 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44345
- feat(ui): move LiteAdmin into the header with a docked side panel by @tin-berri in https://github.com/BerriAI/litellm/pull/44293
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.106.0))
## 1.105.1

- Update upstream from `v1.105.0` to `v1.105.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.105.0...v1.105.1))
- Upstream v1.105.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.105.1))
- fix(proxy): backport #44243 and #44508 to stable/1.105.x for v1.105.1 by @kerry-berri in https://github.com/BerriAI/litellm/pull/46313
## 1.105.0-1

- Add `enable_mcp_stdio` option to set `LITELLM_ENABLE_MCP_STDIO` env var (enables stdio MCP servers in the proxy)
- Add `auto_redirect_sso` option to set `AUTO_REDIRECT_UI_LOGIN_TO_SSO` env var (re-enables auto-redirect to SSO login)

## 1.105.0

- Update upstream from `v1.104.2` to `v1.105.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.104.2...v1.105.0))
- Upstream v1.104.3 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.104.3))
- feat(guardrails): backport the decision model guardrail to stable/1.104.x (#45663) by @yucheng-berri in https://github.com/BerriAI/litellm/pull/45900
- feat(decisions): backport the decisions and Jev follow-ups to stable/1.104.x and bump to 1.104.3 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45906
- feat(ui): backport decision auto-router setup to 1.104 by @joshua-berri in https://github.com/BerriAI/litellm/pull/45914
- chore: rebuild Admin UI bundle for stable/1.104.x by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45924
- fix(guardrails): import the decisions provider list from litellm.decisions.call on stable/1.104.x by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45936
- Upstream v1.105.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.105.0))
- feat(mcp): share compatibility-aware result conversion across tool surfaces by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43089
- fix(caching): propagate auth cache invalidation over Redis Cluster via a node-level pub/sub client by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43110
- feat(model-catalog): add Rust registry validation by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43136
- test(rust): reorganize core crate tests and split cache and OCR suites by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43177
- fix(proxy): give SpendLogToolIndex its own share of the cleanup budget and log a per-run summary by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41768
- feat(rust): hand upstream response headers to the native Messages stream by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43178
- feat(testkit): agent clients for Claude Code, Codex and opencode by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43181
- ci: run migrated unit selections on every event in legacy GHA shards by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43182
- test: move tests/test_litellm root and small trees into tests/unit by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43186
- fix(sso): gate /sso/debug routes behind ENABLE_SSO_DEBUG, off by default by @ojensen-berri in https://github.com/BerriAI/litellm/pull/43150
- refactor(framer): replace Framer trait with tokio-util codecs by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43193
- fix(anthropic): surface Responses bridge stream failures as Anthropic error events by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43126
- test: move tests/test_litellm/llms into tests/unit/llms by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43191
- test: move tests/test_litellm integrations and secret_managers into tests/unit by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43194
- feat(mcp): configure protocol versions and capability discovery by @joshua-berri in https://github.com/BerriAI/litellm/pull/43169
- fix(proxy): record streamed /v1/responses container ownership before the response.completed frame by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43140
- fix(tests): drop the repeated UNIT_FLAG key in test_unit_shard_missing_paths by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43212
- fix(router): count provider budget spend on every API surface by @daqiangganjun in https://github.com/BerriAI/litellm/pull/38172
- fix(responses): fall back on pre-output stream drops, fail truncated streams, honor request_timeout by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43133
- fix(sentry): scrub PII and secrets inside object reprs and nested locals, add SENTRY_SEND_DEFAULT_PII opt-in by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43123
- fix(bedrock): surface a converse-stream 200 that decodes to no events as a 502 instead of an empty turn by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43213
- fix(jwt): let x-litellm-team-id select DB membership teams when the token also carries a team claim by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43206
- feat(integrations): add Databricks Zerobus trace logging callback by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42013
- fix(vertex_ai): keep legacy bucket_name in credential resolution and add GCS_BATCH_BUCKET_NAME env var by @mubashir1osmani in https://github.com/BerriAI/litellm/pull/42803
- feat(xai): add native xAI batches and files support by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42812
- fix(proxy): send a real error event when a /v1/messages stream fails by @4refael in https://github.com/BerriAI/litellm/pull/41826
- fix(logging): redact raw_request when turn_off_message_logging is set in the proxy config by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43219
- fix(router): parse the classifier verdict out of surrounding prose instead of falling to the default tier by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43215
- test(zerobus): move tests into active CI selection by @tin-berri in https://github.com/BerriAI/litellm/pull/43235
- fix(proxy): keep the submitted body out of 422 validation errors by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43231
- test: move tests/test_litellm core utils, routing, responses, caching and rust_bridge into tests/unit by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43199
- chore(cost-map): add fireworks us-only deepseek v4.1 flash priority prices by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43247
- chore(cost-map): sync openrouter prices and add perceptron-mk1.5 by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43246
- fix(cost-map): correct fireworks_ai deepseek-v4p1-flash pricing by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43253
- feat(openrouter): add typesafe/jev-router to the cost map by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43248
- chore(cost-map): add fireworks priority prices for muse glimmer 30b and deepseek v4 flash vision exp by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43252
- refactor(rust): move credential inheritance and SDK limits into a driver preflight by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43259
- fix(router): hold Responses lifecycle events until output so a pre-output fallback announces one response by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43238
- refactor(http): hand out an owned Client and route all providers through the pool by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43245
- test: fix stale and state-leaking tests red on scheduled CircleCI by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43266
- fix(cost-map): retirement dates, chatgpt reasoning flags, bing pricing, bedrock mantle and mythos, azure gpt-5.6 alias, anthropic batch rates, new nebius, openrouter and xai rows by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42951
- refactor(rust): promote anthropic messages out of experimental_pass_through by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43269
- test: stop CI tests from downloading tokenizer files and images by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43257
- fix(rust): preserve nested optional import failures by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43265
- ci: drop main and litellm_* branch filters from the CircleCI litellm-main workflows by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43272
- feat(proxy): email alerts at configured percentages of a team member budget by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42665
- fix(callbacks-legacy-python): traverse and release the retained headers dict by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43274
- test(integration): port langfuse callbacks-in-db coverage to the local harness by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43282
- test(e2e): accept the otel cost write as a linked root trace by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42931
- test: finish the non-proxy half of tests/test_litellm by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43281
- refactor(rust): prepare inference and auth foundations for the gateway by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43287
- feat(rust): add config, router and gateway crates by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43289
- fix(cost-map): remove duplicate openrouter/perceptron/perceptron-mk1.5 entry by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43273
- fix(e2e): resolve the blank-S3 gateway repo root from the litellm package location by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42911
- test(integration): run the Langfuse DB-callback test on its own scratch database by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43288
- refactor(rust): expand logging and test coverage across gateway and Anthropic messages by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43295
- refactor: daily fresh tech debt cleanup, rolling PR (2026-09-25) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43151
- test(proxy_behavior): scope the management proxy fixture to its package so its spend monitor cannot race the spend tests by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43302
- fix(cost-map): registry audit 2026-09-26, MAI-Image-2.5-Flash price, Databricks Claude Opus 5.5, Azure Foundry retirement dates by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43254
- fix(cost-map): price fireworks deepseek v4.1 flash at the prices api value by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/43311
- fix(ci): stop stale CI reds, keep unit tests off the host env, retry CyberArk policy conflicts by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43294
- fix(otel): detach post-response service spans by request phase, name redis spans by operation by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43237
- test(e2e): assert only litellm-owned batch behavior and move the blank S3 env pin to an integration test by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43321
- test(integration): pin the team-admin status-code matrix across every management route by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/43249
- feat(proxy): add fail_closed_rate_limit_enforcement to reject requests with 503 while Redis rate limit counters are unreachable by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43251
- fix(responses): run stream failure and success hooks on the iterating loop instead of blocking it by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43270
- fix(guardrails): block private destinations in custom code http_request and bound guardrail execution time by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43280
- feat(sail): add Sail as a provider with service_tier mapped to its completion window by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42840
- test(mcp): pin server resolution and authorization behavior by @joshua-berri in https://github.com/BerriAI/litellm/pull/43261
- refactor(anthropic): rename experimental_pass_through to pass_through by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43329
- refactor(mcp): add shared server resolver without changing callers by @joshua-berri in https://github.com/BerriAI/litellm/pull/43262
- ci: fail on new unbounded SQL IN lists and add a Prisma chunking helper by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/42629
- test(logging): drain the logging worker after each logging callback test so no later test inherits its events by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43344
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.105.0))
## 1.104.2

- Update upstream from `v1.104.1` to `v1.104.2` ([compare](https://github.com/BerriAI/litellm/compare/v1.104.1...v1.104.2))
- Upstream v1.104.2 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.104.2))
- feat(decisions): backport /v1/systemone, OpenAI-format /v1/decisions and the OpenAI Decisions provider to stable/1.104.x for v1.104.2 (#44236, #45184, #45214) by @mateo-berri in https://github.com/BerriAI/litellm/pull/45190
## 1.104.1

- Update upstream from `v1.104.0` to `v1.104.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.104.0...v1.104.1))
- Upstream v1.104.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.104.1))
- chore(release): refresh dependencies on stable/1.104.x and cut 1.104.1 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44777
- chore(docker): bump pgbouncer to 1.26.0 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/45012
## 1.104.0

- Update upstream from `v1.103.2` to `v1.104.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.103.2...v1.104.0))
- Upstream v1.103.3 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.103.3))
- fix(proxy): enforce the migration check by default and stop building SpendLogs indexes in migrations (stable/1.103.x) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44205
- chore(release): bump litellm-proxy-extras 0.4.100 -> 0.4.100.post1 for stable/1.103.x by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44225
- fix(proxy-extras): stop the migration sanity check from building the hand-built SpendLogs indexes and cut 1.103.3 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44286
- chore(release): backport #42643 to stable/1.103.x by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44309
- chore(deps): bump pyjwt, pypdf, tornado, urllib3 and gitpython for stable/1.103.x by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44352
- chore(release): backport #44341, #44346 to stable/1.103.x by @yuneng-berri in https://github.com/BerriAI/litellm/pull/44404
- test(e2e): backport Together structured-output and text-completion fixes to stable/1.103.x by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/44437
- Upstream v1.104.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.104.0))
- build(deps): re-suppress GHSA-h7x2-h6g9-p789 in osv-scan, mlflow still has no fixed release by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41036
- feat(auth): add breached password detection to password policy by @ojensen-berri in https://github.com/BerriAI/litellm/pull/39321
- feat(auth): add self-service password change and plug plaintext password leaks by @ojensen-berri in https://github.com/BerriAI/litellm/pull/39562
- feat(auth): force password reset for breached or admin-set passwords by @ojensen-berri in https://github.com/BerriAI/litellm/pull/40107
- perf(proxy): serialize /model/info listing once with orjson by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41061
- fix(utils): stop wrapper_async submitting the sync success handler twice by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41058
- test(integration): native responses and messages cost cases by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42010
- fix(proxy): stop re-sending un-resendable spend batches from the Redis buffer by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41994
- fix(router): skip cooldown for background response cost poll 404s by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42046
- fix(router): stamp model_group when retrieving a batch, so batch tokens are attributable (internal copy of #38499) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42062
- test(mcp): restore scoped execution and credential isolation regressions by @joshua-berri in https://github.com/BerriAI/litellm/pull/42050
- feat(proxy)!: refuse to start with an unset, empty, or publicly known master key by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/42019
- docs: stop advertising sk-1234 as the master key in shipped configs and examples by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/42011
- test(logging): add autorouter estimate keys to the GCS pub/sub spend-log golden by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42061
- fix(router): add NotFoundErrorRetries so a retry policy can pin 404 retries by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42045
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42077
- fix(google_genai): forward response schema and tool parameters through the generateContent adapter by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42067
- test(e2e): restore MCP OAuth happy-path coverage (LIT-3467) by @joshua-berri in https://github.com/BerriAI/litellm/pull/42051
- fix(mcp): tools/call no longer 404s on a worker that has not served tools/list by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42072
- chore(prices): sync OpenRouter prices: 7 models, 6 deprecated by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42082
- fix(proxy): wait for the spend-log table before creating startup views by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41974
- fix(guardrails): scan each choice's tool-call arguments apart on n>1 streams and log why a rewrite was discarded by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40986
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42089
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42092
- chore: remove the dead telemetry flag from the SDK, proxy CLI and configs by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42071
- docs(tests): define the tier contract for unit, integration and e2e by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42099
- fix(proxy): coordinate v2 migration startup and qualify container recovery by @yuneng-berri in https://github.com/BerriAI/litellm/pull/40932
- ci(tests): wire tests/unit into CircleCI and keep draining GHA shards green by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42103
- test(unit): block external sockets at import time and add a socket policy regression test by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42113
- fix(ci): excuse retired test-quality rules in the budget ratchet by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42116
- test: migrate wave 1 phase 2 legacy unit tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42108
- test(llms): migrate bedrock, baseten and base_llm batch tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42110
- test(llms): migrate phase 6 provider unit tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42107
- test: migrate nvidia, oci, ocr, oobabooga and openai legacy tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42115
- test: migrate phase 9 legacy llm provider tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42117
- test(llms): migrate phase 7 provider unit tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42114
- test: migrate wave 1 phase 8 legacy llm tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42112
- test(llms): migrate phase 5 provider unit tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42109
- refactor(types): replace Any with proven types in 30 files by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42127
- test(unit): make every tests/unit directory a package so pytest collection is unique by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42135
- test(unit): migrate wave 1 phase 3 anthropic, apiserpent, azure and azure_ai legacy tests by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42118
- test: migrate openai, openai_like and openrouter legacy tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42128
- test: migrate phase 14 wave 2 provider tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42132
- test: migrate phase 16 legacy tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42131
- test: migrate wave 1 phase 1 legacy tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42123
- test: migrate phase 12 legacy llm provider tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42137
- test: migrate phase 15 legacy tests to tests/unit by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42136
- fix(proxy): enforce virtual key budgets for JEV test routing by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41879
- feat(fal_ai): add Seedance 2.5 / 2.0 video generation via fal queue API by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/41980
- chore(prices): sync OpenRouter prices: 11 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42096
- test: migrate legacy provider tests to tests/unit (wave 2, phase 13) by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42145
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42154
- chore(prices): sync OpenRouter prices: 5 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42155
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42157
- fix(auth): reject deactivated JWT users and refresh cached status by @joshua-berri in https://github.com/BerriAI/litellm/pull/42064
- fix(mcp): explain missing public client dependencies by @joshua-berri in https://github.com/BerriAI/litellm/pull/42148
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42162
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42163
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42164
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42166
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42168
- refactor(rust): split token counter backends by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42165
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42169
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42175
- chore(prices): sync OpenRouter prices: 4 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42178
- chore(prices): sync OpenRouter prices: 3 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42179
- chore(prices): sync OpenRouter prices: 1 model by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42182
- feat(rust): add typed secret managers and shared auth adapters by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42173
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42184
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42187
- chore(prices): sync OpenRouter prices: 2 models by @berriai-litellm-provider-info-sync[bot] in https://github.com/BerriAI/litellm/pull/42192
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.104.0))
## 1.103.2

- Update upstream from `v1.103.1` to `v1.103.2` ([compare](https://github.com/BerriAI/litellm/compare/v1.103.1...v1.103.2))
- Upstream v1.103.2 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.103.2))
- chore(release): sync stable/1.103.x to v1.103.1 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43824
- fix(proxy): backport #40541, #43642, and #43656 to stable/1.103.x for v1.103.2 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43897
- fix(anthropic): backport #42152 and #42288 to stable/1.103.x by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/43662
- fix(proxy): backport #43962 to stable/1.103.x by @yuneng-berri in https://github.com/BerriAI/litellm/pull/43984
## 1.103.1

- Update upstream from `v1.103.0` to `v1.103.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.103.0...v1.103.1))
- Upstream v1.103.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.103.1))
## 1.103.0

- Update upstream from `v1.102.1` to `v1.103.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.102.1...v1.103.0))
## 1.102.1

- Update upstream from `v1.102.0` to `v1.102.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.102.0...v1.102.1))
- Upstream v1.102.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.102.1))
- fix(anthropic): backport #42152 and #42288 to stable/1.102.x for v1.102.1 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42538
- feat(typesafe): backport the jev change set to stable/1.102.x for v1.102.1 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42595
- chore(release): backport #42388 and #41462 to stable/1.102.x by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/42618
## 1.102.0

- Update upstream from `v1.101.0` to `v1.102.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.101.0...v1.102.0))
## 1.101.0

- Update upstream from `v1.100.1` to `v1.101.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.100.1...v1.101.0))
## 1.100.1

- Update upstream from `v1.100.0` to `v1.100.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.100.0...v1.100.1))
- Upstream v1.100.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.100.1))
- chore(release): backport #39568 and #39572 to stable/1.100.x and cut 1.100.1 by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40176
- fix(router): backport #39491 to stable/1.100.x so retry breadcrumbs stop retaining every earlier request by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40455
- revert: drop the spend attribution backports from stable/1.100.x by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/40495
## 1.100.0

- Update upstream from `v1.99.1` to `v1.100.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.99.1...v1.100.0))
- Upstream v1.100.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.100.0))
- fix(responses): keep the conversation when chaining previous_response_id on the bridge by @mateo-berri in https://github.com/BerriAI/litellm/pull/37956
- feat(newrelic): per-team New Relic trace routing via team callbacks by @yucheng-berri in https://github.com/BerriAI/litellm/pull/37603
- perf(ci): cache uv dependencies in the lint job by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37783
- perf(ci): fan the budget checkers out across cores by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37784
- ci: port the Postgres suites off CircleCI onto service containers by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37785
- feat(ci): gate patching of SDK internals in tests as TQ008 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37787
- ci: measure enterprise/ coverage by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37788
- ci: run the keyless caching tests that ran in no job by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37790
- fix(ci): run the migration DDL guard, and stop it reading comments as SQL by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37791
- ci: run the enterprise package suite in GitHub Actions by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37798
- perf(ci): give the two longest unit shards the runner's spare cores by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37804
- test(exception-mapping): pin the status and error-shape table every provider maps to by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37807
- fix(terraform): add soft_budget, tags, and soft_budget_alerting_emails to litellm_team by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37918
- fix(ui): theme the created-key box so it follows dark mode by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37985
- fix(ui): restore the public model name tooltip layout in the add model flow by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37986
- fix(ui): render team and org tpm/rpm limits of 0 as 0 instead of Unlimited by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37916
- fix(ui): repoint the key detail URL to the rotated hash after regenerating by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37968
- fix(ui): make playground chat bubbles theme-aware by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37978
- fix(UI): correct skill install command and marketplace setup UX by @ozolam in https://github.com/BerriAI/litellm/pull/33514
- fix(proxy): skip health checks for strategy routers by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37966
- fix(databricks): bill cached tokens at cache rates and add missing Claude pricing by @mateo-berri in https://github.com/BerriAI/litellm/pull/37975
- fix(anthropic): round-trip thinking blocks to OpenAI backends on /v1/messages by @mateo-berri in https://github.com/BerriAI/litellm/pull/37953
- fix(a2a): normalize agent card protocolBinding casing before transport match by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37917
- fix(interactions): track cost and spend for Google Interactions API requests by @mateo-berri in https://github.com/BerriAI/litellm/pull/33310
- fix(bedrock): stop emitting an empty assistant delta after the finish_reason chunk by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36806
- fix(anthropic): reconcile enum with declared type in output_format schema by @dkindlund in https://github.com/BerriAI/litellm/pull/37882
- feat(azure_ai): support entra id / oauth auth on every azure ai foundry route by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/35415
- fix(ui): boot the UI image as an arbitrary uid by anchoring nginx writes under /tmp by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37982
- fix(proxy): parse form-encoded video edit/extension bodies after auth by @Souravrajvi0 in https://github.com/BerriAI/litellm/pull/36513
- fix(anthropic): keep legacy thinking budget_tokens on Claude 4.6 models on /v1/messages by @mateo-berri in https://github.com/BerriAI/litellm/pull/38108
- fix(utils): make prompt_token_calculator count claude models again by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38130
- fix(proxy): keep every value of a repeated form key, and gate the tests that hid it by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/37908
- fix(health): apply model_info.health_check_params to health check probes by @mateo-berri in https://github.com/BerriAI/litellm/pull/38101
- fix(runwayml): route every generation endpoint and fix video cost tracking by @mateo-berri in https://github.com/BerriAI/litellm/pull/38115
- fix(passthrough): attribute spend and release budget reservation on router-model /vllm and /azure routes by @mateo-berri in https://github.com/BerriAI/litellm/pull/38111
- fix: match OpenAI SDK wire format on image/video routes by @mateo-berri in https://github.com/BerriAI/litellm/pull/38104
- fix(ci): give three unit shards a job deadline that outlasts their pytest budget by @tin-berri in https://github.com/BerriAI/litellm/pull/38139
- feat(ui): add Gemini Family auto-router preset by @tin-berri in https://github.com/BerriAI/litellm/pull/38138
- fix(logging_worker): carry queued tasks across event-loop change instead of dropping them by @mateo-berri in https://github.com/BerriAI/litellm/pull/38144
- feat(proxy): enforce vector-store upload security controls on /v1/rag/ingest by @mateo-berri in https://github.com/BerriAI/litellm/pull/38135
- test(e2e): pin require_managed_files enforcement behind a marker-gated stack phase by @mateo-berri in https://github.com/BerriAI/litellm/pull/38117
- refactor(ui): move the dashboard onto class-variance-authority by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38125
- refactor(utils)!: delete prompt_token_calculator by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38132
- fix(auto-router): list configured auto-routers in the usage picker before they have traffic by @tin-berri in https://github.com/BerriAI/litellm/pull/38129
- refactor(ui): install the shadcn field primitive by @yuneng-berri in https://github.com/BerriAI/litellm/pull/38126
- fix(complexity_router): keep both ends of a clipped classifier context turn by @tin-berri in https://github.com/BerriAI/litellm/pull/38141
- fix(ci): ignore-list recursive form-field flatteners in recursive_detector by @mateo-berri in https://github.com/BerriAI/litellm/pull/38149
- fix(passthrough): stop leaking the caller's virtual key on credential-less Vertex passthrough by @mateo-berri in https://github.com/BerriAI/litellm/pull/38114
- fix(router): stop copying forwarded credentials into retry breadcrumbs by @mateo-berri in https://github.com/BerriAI/litellm/pull/38133
- feat(e2e): record and replay streamed provider responses chunk-for-chunk by @mateo-berri in https://github.com/BerriAI/litellm/pull/38136
- fix: tolerate stream chunks without a choices key in stream_chunk_builder by @AkshaySasi in https://github.com/BerriAI/litellm/pull/34382
- fix(files): decode x-litellm-model encoded file_id in chat + responses by @hclsys in https://github.com/BerriAI/litellm/pull/29832
- fix(videos): forward uploaded source file on /v1/videos/edits to the provider by @mateo-berri in https://github.com/BerriAI/litellm/pull/38155
- fix(s3_v2): percent-encode object keys once so signed and sent URLs match by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38005
- feat(ui): add error-code drilldown for failed requests on caching page by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38156
- feat(search): add Grounding with Bing Search (bing_grounding) as a search provider by @mateo-berri in https://github.com/BerriAI/litellm/pull/38119
- ci: ban row-rewriting DML from prisma migrations by @yucheng-berri in https://github.com/BerriAI/litellm/pull/37899
- fix(langsmith): keep root-run ids self-consistent so batch ingest stops rejecting header-tagged requests by @yucheng-berri in https://github.com/BerriAI/litellm/pull/38116
- ci(e2e): record the e2e suite weekly and replay it on weekdays with zero egress by @mateo-berri in https://github.com/BerriAI/litellm/pull/38163
- chore(codeowners): unown ui container plumbing and generated files by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38124
- fix(logging): skip parsing redacted tool call arguments by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38169
- feat(complexity_router): bound the classifier context block, not each turn in it by @tin-berri in https://github.com/BerriAI/litellm/pull/38145
- fix(http_handler): dispose aiohttp session when AsyncHTTPHandler is finalized without a running loop by @anmolg1997 in https://github.com/BerriAI/litellm/pull/36670
- fix(proxy): reset a stuck team member's budget by @yassin-berriai in https://github.com/BerriAI/litellm/pull/37971
- fix(anthropic/bedrock): request summarized adaptive thinking for reasoning_effort and use provider thinking token counts by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37979
- fix(completion_extras): forward reasoning_effort=max through the Responses API bridge by @mateo-berri in https://github.com/BerriAI/litellm/pull/38222
- feat(vertex_ai): add native Vertex AI Interactions API support by @mateo-berri in https://github.com/BerriAI/litellm/pull/38229
- test(mcp): drain the logging worker after each test so queued callbacks cannot leak into the next test by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/38228
- fix(ui): forward OAuth issuer/authorization/token/registration URLs from the MCP server edit form by @yassin-berriai in https://github.com/BerriAI/litellm/pull/38154
- fix(together_ai): default endpoints to api.together.ai instead of api.together.xyz by @mateo-berri in https://github.com/BerriAI/litellm/pull/38233
- fix(bedrock_mantle): register a Bedrock runtime passthrough config so /bedrock/model//invoke works by @mateo-berri in https://github.com/BerriAI/litellm/pull/38231
- fix(router): resolve provider from api_base in deployment validation and acompletion by @mateo-berri in https://github.com/BerriAI/litellm/pull/38235
- fix(model_prices): raise bedrock_mantle gpt-5.6 max_input_tokens to Mantle's enforced 1050000 by @mateo-berri in https://github.com/BerriAI/litellm/pull/38225
- fix(bedrock_mantle): normalize Codex input item types Mantle rejects by @mateo-berri in https://github.com/BerriAI/litellm/pull/38227
- fix(proxy): store the actual selected model in spend logs for Azure Model Router by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37770
- feat(router): per-group supported reasoning efforts with the max level by @tin-berri in https://github.com/BerriAI/litellm/pull/37897
- fix(proxy): stop expected 4xx responses from saturating worker CPU on failure logging by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38102
- fix(caching): use upstream RedisCluster on redis-py with per-connection recovery by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38171
- perf(auth): drop guaranteed-miss internal-cache Redis read from team object lookup by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/38073
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.100.0))
## 1.99.1

- Update upstream from `v1.99.0` to `v1.99.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.99.0...v1.99.1))
- Upstream v1.99.1 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.99.1))
- chore(release): backport #38716 to stable/1.99.x and cut 1.99.1 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/39179
## 1.99.0-2

- Fix `ModuleNotFoundError: No module named 'litellm'` by patching CPython in place so the venv `python` path still activates site-packages

## 1.99.0-1

- Fix startup crash (`GLIBC_2.44' not found` when importing `math`) by running upstream CPython against Wolfi glibc from the same image, instead of Ubuntu 26.04's glibc 2.43

## 1.99.0

- Update upstream from `v1.98.0` to `v1.99.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.98.0...v1.99.0))
- Upstream v1.99.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.99.0))
- chore(typing): drop 1.3k basedpyright errors across 30 Any hotspot files by @mateo-berri in https://github.com/BerriAI/litellm/pull/37073
- fix(proxy): register WebSocket passthrough for OpenAI prefixes by @LHMQ878 in https://github.com/BerriAI/litellm/pull/36151
- fix(bedrock): report uploaded size in the FileObject returned by managed batch uploads by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36392
- fix(batches): support AWS Bedrock batch cancellation via `StopModelInvocationJob` by @ArjunPakhan in https://github.com/BerriAI/litellm/pull/34087
- feat: Async Rust OCR Bridge and MCP OAuth UI Restore by @ArjunPakhan in https://github.com/BerriAI/litellm/pull/31453
- fix(batches): don't crash logging when a completed batch has no output file by @MUSE-CODE-SPACE in https://github.com/BerriAI/litellm/pull/34067
- fix(UI): add default model pin to complexity router UI by @tin-berri in https://github.com/BerriAI/litellm/pull/36615
- feat(ui): add Lite mixed-provider auto-router preset by @tin-berri in https://github.com/BerriAI/litellm/pull/37068
- feat(ui): link key info header to its user, creator, team, and organization by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/37187
- fix(guardrails): scan text on /guardrails/apply_guardrail for Azure Content Safety by @yucheng-berri in https://github.com/BerriAI/litellm/pull/36894
- feat(bedrock): forward LiteLLM identity and metadata into Bedrock requestMetadata by @yassin-berriai in https://github.com/BerriAI/litellm/pull/36861
- fix(azure): rename max_tokens to max_completion_tokens for gpt-5-chat deployments by @yassin-berriai in https://github.com/BerriAI/litellm/pull/36857
- fix(bedrock): preserve cache token usage when invocationMetrics replace the usage block by @brian5021 in https://github.com/BerriAI/litellm/pull/36878
- fix(proxy): registry caches stop per-request tag and end-user Postgres reads in auth by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/36801
- test(e2e): replay a real tool-search assistant turn back to Bedrock Invoke by @yassin-berriai in https://github.com/BerriAI/litellm/pull/36856
- fix(proxy): return 400 naming the missing required param on POST /v1/batches by @mateo-berri in https://github.com/BerriAI/litellm/pull/37199
- fix(ci): bump sqlparse to 0.6.0 to resolve osv-scan CVEs by @mateo-berri in https://github.com/BerriAI/litellm/pull/37200
- fix(ui): stop pairing key spend with the team budget when a key has no budget by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/37196
- fix(guardrails): record MCP tool guardrail evaluations and blocks in … by @Scott-Wilson-ZocDoc in https://github.com/BerriAI/litellm/pull/36978
- fix(proxy): return 400 for non-object metadata and litellm_metadata instead of silent drop or 500 by @mateo-berri in https://github.com/BerriAI/litellm/pull/37203
- fix(anthropic): preserve optional Responses tool properties by @Scott-Wilson-ZocDoc in https://github.com/BerriAI/litellm/pull/36979
- feat(ui): add user ID request log filter by @daniel-meismer-zocdoc in https://github.com/BerriAI/litellm/pull/36781
- fix(anthropic): stop emitting empty thinking blocks on the Responses adapter by @Scott-Wilson-ZocDoc in https://github.com/BerriAI/litellm/pull/36033
- fix(ui): make per-user usage filter searchable by @daniel-meismer-zocdoc in https://github.com/BerriAI/litellm/pull/36790
- refactor(ui): decouple bulk invite from the invite user button by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37061
- fix(helm): bound the migrations Job so a blocked migration cannot stall the release by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36975
- feat(proxy): let USE_V2_MIGRATION_RESOLVER select the v2 migration resolver by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36258
- fix(mcp): scope authorization server issuer by @irosh-colombage-ZocDoc2 in https://github.com/BerriAI/litellm/pull/36482
- fix(responses): unwrap object-form tool_choice before calling the Responses API by @Scott-Wilson-ZocDoc in https://github.com/BerriAI/litellm/pull/36032
- test(ui): query antd controls accessibly instead of by internal CSS class by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37014
- fix(proxy): bill cancelled and failed batches that still produced an output file by @mateo-berri in https://github.com/BerriAI/litellm/pull/37205
- fix(bedrock): read batch usage by payload shape, not by provider name by @marty-sullivan in https://github.com/BerriAI/litellm/pull/37078
- fix(ui): self-contained searchable user filter on the Usage page by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/37206
- revert: don't fix mcp scope authorization server issuer by @mateo-berri in https://github.com/BerriAI/litellm/pull/37220
- fix(mcp): scope authorization server issuer for named MCP servers by @yucheng-berri in https://github.com/BerriAI/litellm/pull/37204
- test(ui): gate dashboard test assertions with testing-library and jest-dom rules by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37018
- feat(shadow-eval): name the shadowed key in job responses and the UI headline by @tin-berri in https://github.com/BerriAI/litellm/pull/37221
- test(ui): assert what collaborators are called with, not merely that they were by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37019
- fix(logging): stop deepcopying results redaction cannot redact by @marty-sullivan in https://github.com/BerriAI/litellm/pull/36638
- fix(gemini): price gemini 3.6 flash at Google's introductory rates on every service tier by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37197
- perf(guardrails): stop sending the conversation twice in the noma v2 payload by @itaimodi in https://github.com/BerriAI/litellm/pull/36764
- fix(streaming): track provider-reported cost when caller omits include_usage by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/35013
- fix: stop rust flag from leaking into upstream provider request bodies by @mateo-berri in https://github.com/BerriAI/litellm/pull/37218
- fix(proxy): return 404 instead of 500 for unresolvable batch and file ids on /v1/batches by @mateo-berri in https://github.com/BerriAI/litellm/pull/37201
- fix(bedrock): validate file-content retrieval against the configured output bucket (#26335) by @kingdoooo in https://github.com/BerriAI/litellm/pull/31435
- fix(proxy): reject out-of-range limit on GET /v1/batches with OpenAI-parity 400 by @mateo-berri in https://github.com/BerriAI/litellm/pull/37198
- fix(batches): price a retrieved batch from its deployment's model and rates (internal copy of #37077) by @mateo-berri in https://github.com/BerriAI/litellm/pull/37219
- feat(ocr): return Azure Document Intelligence's native payload from /v1/ocr via req_format=native by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/37194
- fix(anthropic): fold guardrail-modified leading system rows into top-level system param by @mateo-berri in https://github.com/BerriAI/litellm/pull/37231
- fix(shadow_eval): copy messages before router call and raise judge output cap by @tin-berri in https://github.com/BerriAI/litellm/pull/37232
- feat(proxy): add Amazon Comprehend Medical passthrough provider by @mateo-berri in https://github.com/BerriAI/litellm/pull/37229
- test(ui): settle the in-flight search before the loading tests end by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37227
- test(cli): use example.com placeholder host in base-url trailing slash test by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/37240
- feat(complexity_router): operator-defined tier sets for the LLM classifier by @tin-berri in https://github.com/BerriAI/litellm/pull/37226
- feat(ui): configure the auto router's heuristic scorer from the Admin UI by @tin-berri in https://github.com/BerriAI/litellm/pull/37216
- fix(shadow_eval): drop unused judge reasoning field and salvage truncated verdicts by @tin-berri in https://github.com/BerriAI/litellm/pull/37239
- feat(proxy): proactive model deprecation alerts and `/model/deprecations` endpoint by @mateo-berri in https://github.com/BerriAI/litellm/pull/26900
- refactor(ui): move dashboard toasts from antd message/notification onto sonner by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/37207
- feat(guardrails): track bedrock guardrail usage units per invocation by @mateo-berri in https://github.com/BerriAI/litellm/pull/37225
- fix(proxy): strip callback credentials from the auth object stamped into request metadata by @yucheng-berri in https://github.com/BerriAI/litellm/pull/37233
- fix(guardrails): retry usage upserts only on connection errors by @mateo-berri in https://github.com/BerriAI/litellm/pull/37247
- fix(mcp): oauth discovery must not cause outages by @daniel-meismer-zocdoc in https://github.com/BerriAI/litellm/pull/36599
- test(ui): await the playground model combobox before clicking it by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36850
- refactor(ui): migrate budget and skill forms to react-hook-form and shadcn by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37262
- refactor(ui): migrate tag and memory forms to react-hook-form and shadcn by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37266
- feat(complexity_router): plan-mode tier floor for coding-agent clients by @tin-berri in https://github.com/BerriAI/litellm/pull/37230
- refactor(ui): codemod every toast call site onto lib/toast and delete the antd-era facades by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/37253
- feat(proxy): add /team/daily/activity/aggregated and switch the Usage team tab to it by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/36562
- refactor(ui): migrate user, logging and policy forms to react-hook-form and shadcn by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37303
- refactor(ui): migrate user, policy, and margin forms to shadcn by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37305
- refactor(ui): migrate the regenerate key and team member forms to react-hook-form and shadcn by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37300
- refactor(ui): migrate CloudZero and cost tracking forms to react-hook-form and shadcn by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37312
- refactor(ui): migrate auto router and credential forms to react-hook-form and shadcn by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37304
- refactor(ui): migrate guardrail and vector store forms to react-hook-form and shadcn by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37306
- refactor(ui): migrate prompt, UI access, plugin and MCP filter forms to react-hook-form and shadcn by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37297
- refactor(ui): drop the unreachable user edit modal by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37327
- fix(router): route Responses API input through the auto-router by @mateo-berri in https://github.com/BerriAI/litellm/pull/37333
- refactor(ui): migrate the login, onboarding and search tool forms to react-hook-form and shadcn by @yuneng-berri in https://github.com/BerriAI/litellm/pull/37334
- feat(ui): plan-mode override tier in the auto-router create and edit forms by @tin-berri in https://github.com/BerriAI/litellm/pull/37319
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.99.0))
## 1.98.0

- Update upstream from `v1.97.0` to `v1.98.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.97.0...v1.98.0))
- Upstream v1.98.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.98.0))
- fix(bedrock): drop toolSpec.strict for Claude Sonnet 5 on Converse by @kr0k in https://github.com/BerriAI/litellm/pull/33196
- fix(batches): attribute Vertex passthrough batch cost to key/team/tags by @yucheng-berri in https://github.com/BerriAI/litellm/pull/34456
- docs: rewrite the CLAUDE.md comment rule with explicit exceptions by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36301
- fix(proxy): scope file list pagination cursors to the caller by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36093
- fix(proxy): skip prisma-dependent hooks when no database is attached by @mateo-berri in https://github.com/BerriAI/litellm/pull/36273
- fix(proxy): report has_more false on caller-scoped file list pages by @mateo-berri in https://github.com/BerriAI/litellm/pull/36326
- fix(proxy): restore management_v1 query-param validation under fastapi>=0.140.7 by @HuanQian571 in https://github.com/BerriAI/litellm/pull/35773
- fix(proxy): stop /{provider}/v1/files from capturing /openai_passthrough by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36092
- chore(typing): remove 914 basedpyright Any errors across 16 hotspot files by @mateo-berri in https://github.com/BerriAI/litellm/pull/36386
- fix(router): keep batch fallbacks inside the model group that owns the file by @mateo-berri in https://github.com/BerriAI/litellm/pull/36181
- feat(ptu): configure provisioned-throughput flat cost on a model deployment by @yucheng-berri in https://github.com/BerriAI/litellm/pull/35341
- docs: clarify the CLAUDE.md comment exceptions are any-of by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36421
- docs: replace the Changes PR template section with Caveats by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36423
- fix(bedrock): enable native structured output for GLM 5 and DeepSeek V3.2 by @alexshtf in https://github.com/BerriAI/litellm/pull/35669
- feat(ptu): daily rollup writes per-model PTU flat cost by active hour by @yucheng-berri in https://github.com/BerriAI/litellm/pull/35343
- feat(logging): add opt-in session_id and trace_id correlation to JSON log records via contextvars by @deepanshululla in https://github.com/BerriAI/litellm/pull/34418
- feat(ptu): surface PTU flat cost on the daily activity read path by @yucheng-berri in https://github.com/BerriAI/litellm/pull/35391
- feat(router): add per-deployment allowed_fails_policy and cooldown_time override support by @deepanshululla in https://github.com/BerriAI/litellm/pull/34416
- feat(ptu): add PTU inputs to the model form and flat cost to the Usage page by @yucheng-berri in https://github.com/BerriAI/litellm/pull/35393
- fix(cost): price dict-shaped image input token details at the image rate by @vairodp in https://github.com/BerriAI/litellm/pull/33490
- fix(model_prices): refresh deprecation dates, correct xAI pricing and add missing provider models by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36403
- feat(ptu): gate PTU flat-cost attribution behind an opt-in env var by @yucheng-berri in https://github.com/BerriAI/litellm/pull/36138
- ci: cache Prisma CLI and engine binaries, split test timeout from setup by @mateo-berri in https://github.com/BerriAI/litellm/pull/36417
- feat(rate limiting): configurable estimated output tokens per key, team and model by @yassin-berriai in https://github.com/BerriAI/litellm/pull/36143
- fix(ui): hide admin-only Logs tabs from roles that cannot call their endpoints by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36333
- test(proxy): guard management_v1 against fastapi names removed in supported releases by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36336
- fix(ui): gate policy and prompt lookups on an admin capability by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36335
- build(deps): bump pypdf to 6.15.0 to clear osv-scan by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36350
- fix(proxy): isolate guardrail load failures per row by @yucheng-berri in https://github.com/BerriAI/litellm/pull/36432
- fix(ui): gate organization and agent usage views behind capabilities by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36334
- fix(reset_budget_job): atomic budget cascade with chunked reset scans by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/36287
- feat(proxy): add GET /v1/indexes to list vector store indexes by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/36289
- feat(ui): show vector store indexes on the Vector Stores page by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/36306
- fix(proxy): treat SAML as configured in UI SSO detection by @fancybear-dev in https://github.com/BerriAI/litellm/pull/36196
- fix(bedrock): reject Anthropic server-side web_search tool with actionable error by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/36473
- fix(ui): open the classifier prompt editor above the edit auto-router form by @tin-berri in https://github.com/BerriAI/litellm/pull/36438
- fix(arize): trace MCP tool calls instead of crashing on CallToolResult by @yucheng-berri in https://github.com/BerriAI/litellm/pull/36453
- refactor(ui): make illegal DataTable prop combinations unrepresentable by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36470
- fix(ui): scope Virtual Keys and Logs team lists to the caller by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36472
- fix(ui): gate the Old Usage page behind a proxy-admin capability by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36469
- docs(terraform): describe the provider release as automatic by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36467
- feat(proxy): add per-deployment keepalive_seconds SSE heartbeat to prevent load-balancer timeout on long streams by @deepanshululla in https://github.com/BerriAI/litellm/pull/34423
- fix(router): cool down failed fallback deployments and correct cooldown TTL after Redis backfill by @deepanshululla in https://github.com/BerriAI/litellm/pull/35104
- perf(spend): write each daily spend batch in one upsert statement by @yassin-berriai in https://github.com/BerriAI/litellm/pull/36448
- fix(ui): gate four sidebar pages on the roles their endpoints allow by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36475
- fix(ui): restore the Logs Deleted Teams tab for organization admins by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36478
- fix(websearch): stop leaking interception control fields to providers by @yassin-berriai in https://github.com/BerriAI/litellm/pull/36480
- test(e2e): cover the Anthropic web_search server tool on Bedrock by @yassin-berriai in https://github.com/BerriAI/litellm/pull/36443
- fix(router): warn when a deployment's credentials contradict its provider by @yassin-berriai in https://github.com/BerriAI/litellm/pull/36486
- fix: net prompt-caching savings against the cache-write premium by @tin-berri in https://github.com/BerriAI/litellm/pull/36452
- feat(ui): deployment affinity toggle for the auto-router by @tin-berri in https://github.com/BerriAI/litellm/pull/36302
- fix(bedrock): use deployment credentials for AWS requests by @daleselaji-dev in https://github.com/BerriAI/litellm/pull/36160
- fix(anthropic): preserve midturn system corrections by @eugene-yao-zocdoc in https://github.com/BerriAI/litellm/pull/34290
- fix(email): stop duplicate legacy invitation email and fix its onboarding link by @mubashir1osmani in https://github.com/BerriAI/litellm/pull/36455
- feat(ui): show models under each tier in routing benchmark chart by @tin-berri in https://github.com/BerriAI/litellm/pull/36291
- fix(proxy): inject streaming usage cost on openai passthrough streams by @mateo-berri in https://github.com/BerriAI/litellm/pull/36503
- docs: require a user flow and live-proxy proof in bug reports by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36498
- fix(proxy): add config_updated_at audit timestamp for virtual keys by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/36488
- docs: require a user flow and a stuck-at proof in feature requests by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36500
- feat(router): add required-AND (&) tag prefix and allow_fail_open flag by @deepanshululla in https://github.com/BerriAI/litellm/pull/36193
- feat(proxy): per-key prompt caching toggle via enable_prompt_caching by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/36466
- fix(bedrock): send tool-search beta header for Haiku 4.5 on Invoke /v1/messages by @mateo-berri in https://github.com/BerriAI/litellm/pull/36502
- fix(bedrock): preserve adaptive thinking effort through the /v1/messages bridge by @mateo-berri in https://github.com/BerriAI/litellm/pull/36507
- ci: retry transient network fetch failures in lint workflow by @mateo-berri in https://github.com/BerriAI/litellm/pull/36563
- fix(ui): stub useIsOrgAdmin in UsageTab tests so useCan needs no QueryClient by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/36565
- fix(alerting): dedupe scheduled Slack spend reports across pods by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/36489
- chore(typing): clear 1.6k basedpyright Any errors across 56 files by @mateo-berri in https://github.com/BerriAI/litellm/pull/36543
- fix(bedrock): add text block to converse user messages carrying documents by @mateo-berri in https://github.com/BerriAI/litellm/pull/36499
- fix(deps): ship boto3 with the base SDK so bedrock works out of the box by @mubashir1osmani in https://github.com/BerriAI/litellm/pull/36568
- fix(model_prices): add provider-announced deprecation dates for Bedrock, Mistral, Cohere and Gemini models by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/36538
- chore: bump litellm-enterprise 0.1.54 -> 0.1.55, litellm-proxy-extras 0.4.84 -> 0.4.85, litellm 1.97.0 -> 1.98.0 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36577
- fix(bedrock_guardrails): skip ApplyGuardrail when there is no content to scan by @yucheng-berri in https://github.com/BerriAI/litellm/pull/36441
- fix(e2e): assert on the gen-AI span that served the stream, not the span count by @yassin-berriai in https://github.com/BerriAI/litellm/pull/36582
- test(e2e): harden vendor API coverage by @mubashir1osmani in https://github.com/BerriAI/litellm/pull/34557
- test(e2e): add reproducers for passthrough and model budget gaps by @mubashir1osmani in https://github.com/BerriAI/litellm/pull/34657
- test(e2e): cover google-native generateContent framing and prometheus queue time by @mubashir1osmani in https://github.com/BerriAI/litellm/pull/34650
- chore(ci): promote internal staging to main by @tin-berri in https://github.com/BerriAI/litellm/pull/36560
- feat(router): make routing groups callable as virtual models and list them in /v1/models by @tin-berri in https://github.com/BerriAI/litellm/pull/36519
- fix(xai): bill web_search from server_side_tool_usage_details by @geraint0923 in https://github.com/BerriAI/litellm/pull/30817
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.98.0))
## 1.97.0

- Update upstream from `v1.96.2` to `v1.97.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.96.2...v1.97.0))
## 1.96.2

- Update upstream from `v1.96.0` to `v1.96.2` ([compare](https://github.com/BerriAI/litellm/compare/v1.96.0...v1.96.2))
- Upstream v1.96.2 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.96.2))
- chore(release): backport proxy request-handling maintenance and refresh runtime deps for 1.96.1 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36494
- bump: version 1.96.1 → 1.96.2 (1.96.1 burned by the PyPI storage failure) by @yuneng-berri in https://github.com/BerriAI/litellm/pull/36570
## 1.96.0

- Update upstream from `v1.95.0` to `v1.96.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.95.0...v1.96.0))
## 1.95.0-2

- Rebuild images after codenotary/`app_config` migration so CI publishes updated manifests

## 1.95.0-1

- Remove deprecated `codenotary` field from config and build metadata
- Replace legacy `addon_config` map type with `app_config`

## 1.95.0

- Update upstream from `v1.94.1` to `v1.95.0` ([compare](https://github.com/BerriAI/litellm/compare/v1.94.1...v1.95.0))
## 1.94.1

- Update upstream from `v1.93.0` to `v1.94.1` ([compare](https://github.com/BerriAI/litellm/compare/v1.93.0...v1.94.1))
- Upstream v1.94.0 ([notes](https://github.com/BerriAI/litellm/releases/tag/v1.94.0))
- feat(ui): working Test Connection for the complexity auto router by @akapur99 in https://github.com/BerriAI/litellm/pull/32950
- fix(xecguard): use StandardLoggingGuardrailInformation in logging hook by @yucheng-berri in https://github.com/BerriAI/litellm/pull/32911
- feat(ui): adopt openapi-react-query ($api) and convert useCustomers by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/32949
- refactor(ui): colocate the mcp-servers view, keeping the shared mcp_tools surface by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/32968
- refactor(ui): convert endpoint usage charts to shadcn/recharts by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/32723
- fix(proxy-auth): stop unrecognized model namespaces slipping through provider wildcard keys by @mateo-berri in https://github.com/BerriAI/litellm/pull/32979
- feat(router): random-pick multi-model complexity tiers by @krrish-berri-2 in https://github.com/BerriAI/litellm/pull/32967
- fix(xecguard): sanitize scan result before recording it for logging by @yucheng-berri in https://github.com/BerriAI/litellm/pull/32935
- fix(auto_router): filter embedding models in complexity tab dropdowns, require all tiers, inline validation by @akapur99 in https://github.com/BerriAI/litellm/pull/32978
- fix(anthropic): translate raw adaptive thinking for pre-4.6 models on chat completions and Bedrock Converse by @akapur99 in https://github.com/BerriAI/litellm/pull/32944
- feat(router): add Router(plugins=[...]) routing-plugin pipeline by @krrish-berri-2 in https://github.com/BerriAI/litellm/pull/32972
- feat(router): soft-floor adaptive mode for complexity router by @krrish-berri-2 in https://github.com/BerriAI/litellm/pull/32947
- docs(github): add QA runbook section to the PR template by @mateo-berri in https://github.com/BerriAI/litellm/pull/32965
- fix(model_cost): add supports_reasoning: false to Gemini image generation models by @mateo-berri in https://github.com/BerriAI/litellm/pull/32836
- build(dev-env): add make bootstrap and unprovisioned-checkout preflight to pre-commit by @mateo-berri in https://github.com/BerriAI/litellm/pull/32981
- ci(ui): report only error-level knip findings in CI by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/32971
- feat(batches): track cost for unmanaged Bedrock batches, generalize the flag by @Sameerlite in https://github.com/BerriAI/litellm/pull/32315
- fix(guardrails): walk custom_tool_call_output items in _content_utils by @yucheng-berri in https://github.com/BerriAI/litellm/pull/32969
- fix: show and allow editing team model aliases after team creation by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/33047
- chore(deps): bump pillow to 12.3.0 to resolve osv-scan CVEs by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33093
- feat(mcp): mint gateway-bound envelope at the token endpoint for dcr_bridge oauth_delegate by @tin-berri in https://github.com/BerriAI/litellm/pull/32828
- fix(mcp): surface rejected delegate-auth upstream tokens as connect-time 401 by @tin-berri in https://github.com/BerriAI/litellm/pull/32741
- fix(proxy): track unauthenticated pass-through requests in spend logs by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/32410
- feat(lasso): send source.type for Used By attribution by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33090
- fix(responses): continue MCP gateway tool turns from the final response and surface failures by @thibault-linktree in https://github.com/BerriAI/litellm/pull/33025
- fix(responses): continue MCP gateway tool turns from the final response and surface failures by @tin-berri in https://github.com/BerriAI/litellm/pull/33099
- fix(completion): forward aws credential kwargs into litellm_params so the responses bridge keeps WIF auth by @mateo-berri in https://github.com/BerriAI/litellm/pull/32956
- fix(ui): respect litellm_key_header_name in BYOK credential save and workflow runs fetches by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/33103
- refactor(ui): standardize debounce waits behind shared DEBOUNCE_WAIT_MS constant by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/33040
- feat(ui): rebuild the Virtual Keys table on the shared DataTable by @yuneng-berri in https://github.com/BerriAI/litellm/pull/32991
- fix: redact async complete streaming response for custom callbacks by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33106
- build(ui): bump @tanstack/react-pacer from 0.2.0 to 0.22.1 by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/33041
- fix(ui): address Virtual Keys redesign review nits by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33112
- fix(openai/responses): clamp max_output_tokens below API minimum by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/33098
- fix(prometheus): read v3 rate limiter remaining values for per-key model gauges by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33119
- fix(ui): drop w-full from page-content wrappers to remove 32px horizontal overflow by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33118
- refactor(ui): migrate straightforward value debounces to react-pacer by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/33042
- feat(mcp): interactive SSO sign-in for dcr_bridge oauth_delegate DCR clients by @tin-berri in https://github.com/BerriAI/litellm/pull/32946
- test(proxy): add regression tests for management_endpoints edge cases by @yuneng-berri in https://github.com/BerriAI/litellm/pull/32976
- fix(auto-router): correct Responses API tool_choice shape and propagate alias litellm_params by @krrish-berri-2 in https://github.com/BerriAI/litellm/pull/32974
- fix(ui): render the sidebar scrollbar with shadcn ScrollArea by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33124
- refactor(ui): migrate callback debounce sites to react-pacer with regression tests by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/33043
- chore: add CODEOWNERS for ui and proxy UI build artifacts by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33131
- feat(mcp): client-held refresh envelope for the dcr_bridge oauth_delegate flow by @tin-berri in https://github.com/BerriAI/litellm/pull/32980
- feat(ui): rebuild the Teams table on the shared DataTable by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33128
- fix(mcp): relay upstream OAuth token and DCR rejections instead of a generic 500 by @tin-berri in https://github.com/BerriAI/litellm/pull/33113
- fix(keys): persist key_type so the UI shows correct key scope instead of "All Proxy Models" by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/33115
- feat(router): opt-in session affinity for complexity router by @krrish-berri-2 in https://github.com/BerriAI/litellm/pull/33126
- feat(prometheus): expose video duration and image count consumption metrics by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33138
- test(e2e): otel trace completeness on /chat/completions by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33132
- fix(sso): paginate through all pages when fetching service principal group assignments by @ryan-crabbe-berri in https://github.com/BerriAI/litellm/pull/33149
- test(e2e): otel trace completeness on /v1/messages by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33133
- feat(ui): add adaptive routing settings to Auto-Router v2 by @krrish-berri-2 in https://github.com/BerriAI/litellm/pull/33146
- refactor(mcp): extract the dcr_bridge token flow into bridge_token_flow.py by @tin-berri in https://github.com/BerriAI/litellm/pull/33141
- chore: bump litellm 1.93.0 -> 1.94.0, litellm-enterprise 0.1.49 -> 0.1.50, litellm-proxy-extras 0.4.76 -> 0.4.77 by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33229
- fix(proxy): route master key to team-scoped models by @kunal2002 in https://github.com/BerriAI/litellm/pull/32926
- chore(deps): pin httplib2 and setuptools transitive floors by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33233
- feat(ui): left-anchor the Create Key and Create Team CTAs by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33248
- fix(anthropic/passthrough): drop incompatible temperature when downgrading adaptive thinking for pre-4.6 models by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/33244
- fix(guardrails): run apply_guardrail-style model-level pre_call guardrails at deployment hook by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33136
- fix(proxy)!: enforce user budget on team keys (read-time + reservation) with UI opt-out by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/32005
- fix(e2e): bound spend-log snapshots to a /spend/logs/v2 window by @mubashir1osmani in https://github.com/BerriAI/litellm/pull/33265
- test(e2e): cover key rpm/tpm rate limiting, window reset, and pacing headers by @mateo-berri in https://github.com/BerriAI/litellm/pull/32914
- fix(anthropic): use native output capability by @krrish-berri-2 in https://github.com/BerriAI/litellm/pull/33235
- fix(ci): retry setup-uv installs to survive transient manifest fetch failures by @mateo-berri in https://github.com/BerriAI/litellm/pull/33279
- fix(proxy): never log raw virtual keys in key insertion debug output by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33268
- fix(bedrock_mantle): route xai.grok-4.3 via /openai/v1 frontier path by @marty-sullivan in https://github.com/BerriAI/litellm/pull/33027
- feat(pricing): add gemini-omni-flash-preview with video output token pricing by @mateo-berri in https://github.com/BerriAI/litellm/pull/33274
- fix(auth): scope the JWT enterprise gate to actual JWTs by @mubashir1osmani in https://github.com/BerriAI/litellm/pull/33296
- fix(s3): sanitize slashes in response-id-derived object key file name by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33271
- refactor(ui): migrate guardrails table onto shared DataTable by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33303
- chore(ci): promote internal staging to main by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33308
- feat(guardrails): streaming text transformation in generic_guardrail_api by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33110
- test(e2e): cover model-aware mid-conversation system handling on Bedrock Invoke /v1/messages by @mateo-berri in https://github.com/BerriAI/litellm/pull/32963
- test(claude_code): move the Claude Code compatibility matrix under tests/e2e by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/32548
- chore(ci): sync litellm_internal_staging into daily OSS branch by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33337
- feat(bedrock guardrails): add resource-less InvokeGuardrailChecks (detect-only) mode by @yucheng-berri in https://github.com/BerriAI/litellm/pull/33299
- Revert "chore(ci): sync litellm_internal_staging into daily OSS branch" by @yuneng-berri in https://github.com/BerriAI/litellm/pull/33339
- fix(websearch): intercept web search on the Responses API by @devin-ai-integration[bot] in https://github.com/BerriAI/litellm/pull/33129
- … truncated upstream notes ([full notes](https://github.com/BerriAI/litellm/releases/tag/v1.94.0))
## 1.93.0-4

- Fix startup failure after Ubuntu 26.04 base upgrade (`openssl: undefined symbol: BIO_f_zlib` / Prisma `Not connected to the query engine`) by using the base image OpenSSL instead of putting Wolfi OpenSSL on `LD_LIBRARY_PATH`

## 1.93.0-3

- Update base image to Ubuntu 26.04 (Node 22 via apt; fixes Playwright MCP)

## 1.93.0-2

- Fix MCP stdio servers that use `npx` (e.g. Playwright) failing with `[Errno 2] No such file or directory` by installing `npm` alongside `nodejs`

## 1.93.0-1

- Fix Docker build for upstream v1.93.0: package Prisma from `/opt/prisma` instead of removed `/root/.cache/prisma*` paths, and pin `PRISMA_*` env vars for offline migrations

## 1.86.14-5

- Fix `aarch64` permanently and update LiteLLM to 1.86.2. Root cause of the earlier `import: command not found` crashes: litellm's versioned `vX.Y.Z-stable` images publish a broken `linux/arm64` variant whose manifest claims arm64 but contains amd64 binaries (verified on the registry), so the bundled Python could never run on aarch64 regardless of build-time platform pinning. Switched the upstream source to `ghcr.io/berriai/litellm:main-stable` (litellm's recommended, genuinely multi-arch image), pinned by its multi-arch index digest. The redundant `--platform` pin on the upstream stage was removed.

## 1.83.14-4

- Actually fix the `aarch64` arch mismatch from `1.83.14-3`. Pinning the upstream stage with `linux/${BUILD_ARCH}` did not work (the `aarch64` arch string isn't the canonical `arm64`, so the build still pulled amd64 Python). Verified against the published `aarch64` image: base binaries were `arm64` but the bundled Python/OpenSSL were `amd64`. Now uses `FROM --platform=${TARGETPLATFORM}`, the canonical platform buildx derives from the HA builder's `--platform linux/arm64`.

## 1.83.14-3

- Fix `aarch64` builds crashing with `import: command not found` / shell syntax errors. The upstream stage is now pinned with `FROM --platform=linux/${BUILD_ARCH}`, so the bundled Python matches the target architecture instead of defaulting to the build host's `amd64` (which the kernel can't exec, causing the `#!python` shebang to fall back to `/bin/sh`).

## 1.83.14-2

- Fix container exiting with `exec: litellm: not found`. Upstream now ships the CLI in a uv virtualenv (`/app/.venv/bin/litellm`); `run.sh` puts `/app/.venv/bin` on `PATH` so the entrypoint resolves. The binary and its deps were already bundled via `/app`.

## 1.83.14-1

- Fix container failing to start (`FATAL: Unknown log_level:`). The build no longer overwrites the base image's system OpenSSL, which had broken the `curl` that bashio/s6 use to reach the Supervisor API at boot. The upstream OpenSSL 3.6 is now isolated to the LiteLLM process via `LD_LIBRARY_PATH`.

## 1.81.12-1

- Add `store_model_in_db` boolean option to persist model definitions in the database

## 1.0.0

- Initial release with LiteLLM proxy server
- OpenAI-compatible API endpoint on port 4000
- Web UI at `/ui` for model management and cost tracking
- PostgreSQL database support for persistent key and budget tracking
- User-defined model configuration via `/config/litellm_config.yaml`
