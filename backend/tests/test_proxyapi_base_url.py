"""Миграция ProxyAPI: единый base URL https://api.proxyapi.ru/v1."""

from app.config import PROXYAPI_UNIFIED_BASE_URL, Settings, normalize_proxyapi_base_url


def test_normalize_legacy_openai_subdomain() -> None:
    assert (
        normalize_proxyapi_base_url("https://openai.api.proxyapi.ru/v1")
        == PROXYAPI_UNIFIED_BASE_URL
    )


def test_normalize_legacy_path_prefixes() -> None:
    for legacy in (
        "https://api.proxyapi.ru/openai/v1",
        "https://api.proxyapi.ru/anthropic/v1",
        "https://api.proxyapi.ru/openrouter/v1",
        "https://api.proxyapi.ru/compat/v1",
        "https://api.proxyapi.ru/openai/",
    ):
        assert normalize_proxyapi_base_url(legacy) == PROXYAPI_UNIFIED_BASE_URL


def test_normalize_keeps_unified_url() -> None:
    assert normalize_proxyapi_base_url(PROXYAPI_UNIFIED_BASE_URL) == PROXYAPI_UNIFIED_BASE_URL
    assert normalize_proxyapi_base_url("https://api.proxyapi.ru/v1/") == PROXYAPI_UNIFIED_BASE_URL


def test_settings_coerces_legacy_base_url() -> None:
    s = Settings(
        proxyapi_api_key="sk-test",
        proxyapi_base_url="https://openai.api.proxyapi.ru/v1",
    )
    assert s.proxyapi_base_url == PROXYAPI_UNIFIED_BASE_URL
