"""模块元信息、services 白名单与版本三处一致性测试"""

import tomllib
from pathlib import Path

import RateLimiter
from ErisPulse import BaseModule, ModuleMeta
from RateLimiter import Main

REPO_ROOT = Path(__file__).resolve().parents[1]

META_FIELDS = ("name", "version", "description", "author", "min_sdk_version")
REQUIRED_LANGS = {"zh-CN", "zh-TW", "en", "ja", "ru"}


def _pyproject() -> dict:
    return tomllib.loads((REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8"))


def _meta() -> dict:
    meta = Main.get_meta()
    assert isinstance(meta, ModuleMeta)
    return meta.to_dict()


def test_main_is_base_module():
    assert issubclass(Main, BaseModule)


def test_meta_fields_present():
    meta = _meta()
    missing = [field for field in META_FIELDS if not meta.get(field)]
    assert not missing, f"ModuleMeta 缺少字段: {missing}"


def test_meta_declares_name_and_author():
    meta = _meta()
    assert meta["name"] == "RateLimiter"
    assert meta["author"] == "wsu2059q"


def test_meta_description_is_i18n_dict():
    description = _meta()["description"]
    assert isinstance(description, dict)
    assert description["i18n"] == "rate_limiter.meta.description"
    assert description["default"]


def test_meta_group_and_tags():
    meta = _meta()
    assert meta["group"] == "管理"
    assert meta["tags"]


def test_meta_services_whitelist_callable():
    services = _meta()["services"]
    assert isinstance(services, list)
    for item in services:
        name = item if isinstance(item, str) else item["name"]
        assert not name.startswith("_")
        assert callable(getattr(Main, name, None)), name


def test_meta_description_key_registered():
    from RateLimiter.Core import _TRANSLATIONS

    assert set(_TRANSLATIONS) == REQUIRED_LANGS
    for lang, table in _TRANSLATIONS.items():
        assert table["rate_limiter.meta.description"].strip(), lang


def test_version_triple_consistency():
    meta = _meta()
    assert (
        _pyproject()["project"]["version"]
        == RateLimiter.__version__
        == meta["version"]
        == "1.0.2"
    )
    changelog = (REPO_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert "## [1.0.2]" in changelog


def test_min_sdk_mirror_consistent():
    meta = _meta()
    assert meta["min_sdk_version"] == "2.10.0"
    assert _pyproject()["tool"]["erispulse"]["min_sdk"] == meta["min_sdk_version"]


def test_entry_point_unchanged():
    entry_points = _pyproject()["project"]["entry-points"]["erispulse.module"]
    assert entry_points["RateLimiter"] == "RateLimiter:Main"
