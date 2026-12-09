from dataclasses import dataclass

PROXYAPI_OPENAI_PROVIDER = "openai"


def proxyapi_litellm_model(model: str) -> str:
    """CrewAI/LiteLLM: обязателен provider/model (например openai/gpt-4.1-mini)."""
    name = (model or "").strip()
    if not name:
        return name
    if "/" in name:
        return name
    return f"{PROXYAPI_OPENAI_PROVIDER}/{name}"


def proxyapi_chat_model(model: str) -> str:
    """OpenAI SDK / ProxyAPI chat.completions — тот же формат, что в PROXYAPI_MODEL."""
    return proxyapi_litellm_model(model)


@dataclass(frozen=True)
class ModelPricing:
    model: str
    input_rub_per_1m: float
    output_rub_per_1m: float
    rationale: str


# Тарифы ProxyAPI (₽ / 1M токенов, НДС). Каталог: https://proxyapi.ru/models/browse
# openai/gpt-4.1-nano в каталоге нет (Model not supported) — не назначать агентам.
PRICING_RUB: dict[str, ModelPricing] = {
    "gpt-4.1": ModelPricing("gpt-4.1", 516.0, 2062.0, "Максимум качества, дороже."),
    "gpt-4.1-mini": ModelPricing("gpt-4.1-mini", 104.0, 413.0, "Основная модель агентов: баланс качества и цены."),
}


# Минимально достаточные рекомендации (качество дайджеста + экономия).
# Прямой вызов ProxyAPI (без Crew) для оптимального порядка пятёрки на шаге 2.
STEP2_AI_ORDER_MODEL = "gpt-4.1-mini"

AGENT_MODEL_RECOMMENDATIONS: dict[str, str] = {
    "NewsResearchAgent": "gpt-4.1-mini",
    "SourceVerificationAgent": "gpt-4.1-mini",
    "ScoringAgent": "gpt-4.1-mini",
    "OrderingAgent": "gpt-4.1-mini",
    "AnalyticsAgent": "gpt-4.1-mini",
    "ReaderCopyAgent": "gpt-4.1-mini",
    "PlatformWriterAgent": "gpt-4.1-mini",
    "ImagePromptAgent": "gpt-4.1-mini",
    "QualityControlAgent": "gpt-4.1-mini",
}
