from types import SimpleNamespace

import pytest

from app.services.digest_service import DigestService


def test_fill_public_description_translates_english_excerpt(monkeypatch: pytest.MonkeyPatch):
    svc = DigestService.__new__(DigestService)
    svc.proxy = SimpleNamespace(chat=lambda **_kwargs: "unused")
    ru = (
        "Небольшой отскок в этом году почти не изменил затяжной спад: бренды "
        "теряют покупателей, а спрос в Китае остаётся слабым. Bain ожидает рост "
        "продаж люкса около 0,4% в 2027 году за счёт США."
    )
    monkeypatch.setattr(
        DigestService,
        "_translate_blurb_to_russian",
        lambda self, url, text: ru,
    )
    item = {
        "url": "https://example.com/bain-luxury",
        "title": "Продажи люксовых товаров вырастут на 0,4% в 2027 году благодаря США, прогнозирует Bain",
        "description": "",
        "article_excerpt": (
            "A modest rebound this year has done little to reverse a prolonged downturn "
            "as brands continue to lose customers and Chinese demand remains weak. "
            "Bain forecasts luxury sales growth of about 0.4% in 2027 thanks to the US."
        ),
    }
    DigestService._fill_public_candidate_description(svc, item)
    assert "Bain" in item["description"] or "люкс" in item["description"].lower()
    assert len(item["description"]) >= 40


def test_fill_public_description_keeps_russian():
    svc = DigestService.__new__(DigestService)
    svc.proxy = SimpleNamespace(chat=lambda **_kwargs: "should not be called")
    item = {
        "url": "https://example.com/a",
        "title": "Volga Fashion Week в Казани",
        "description": (
            "21–22 ноября в Казани пройдет Volga Fashion Week: показы российских дизайнеров "
            "и деловая программа для представителей индустрии моды."
        ),
        "article_excerpt": "",
    }
    DigestService._fill_public_candidate_description(svc, item)
    assert "Volga Fashion Week" in item["description"]
