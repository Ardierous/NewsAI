from app.crew.model_policy import proxyapi_chat_model, proxyapi_litellm_model


def test_litellm_model_adds_openai_prefix():
    assert proxyapi_litellm_model("gpt-4.1-mini") == "openai/gpt-4.1-mini"
    assert proxyapi_litellm_model("openai/gpt-4.1") == "openai/gpt-4.1"


def test_chat_model_same_as_litellm():
    assert proxyapi_chat_model("gpt-4.1-mini") == "openai/gpt-4.1-mini"


def test_agents_use_catalog_models_only():
    from app.crew.model_policy import AGENT_MODEL_RECOMMENDATIONS

    # gpt-4.1-nano снят с каталога ProxyAPI (Model not supported).
    assert "nano" not in " ".join(AGENT_MODEL_RECOMMENDATIONS.values()).lower()
    assert all(v.endswith("gpt-4.1-mini") or v == "gpt-4.1-mini" for v in AGENT_MODEL_RECOMMENDATIONS.values())
