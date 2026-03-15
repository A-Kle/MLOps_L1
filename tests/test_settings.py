import pytest
from settings import Settings


def test_settings_loaded_correctly():
    settings = Settings()
    assert settings.APP_NAME == "mlops_l1"
    assert settings.ENVIRONMENT == "test"
    assert settings.API_KEY == "fake-api-key-for-testing"


def test_settings_environment_must_be_valid():
    with pytest.raises(Exception):
        Settings(ENVIRONMENT="invalid")


def test_settings_environment_accepts_dev():
    settings = Settings(ENVIRONMENT="dev")
    assert settings.ENVIRONMENT == "dev"


def test_settings_environment_accepts_prod():
    settings = Settings(ENVIRONMENT="prod")
    assert settings.ENVIRONMENT == "prod"


def test_settings_environment_accepts_test():
    settings = Settings(ENVIRONMENT="test")
    assert settings.ENVIRONMENT == "test"
