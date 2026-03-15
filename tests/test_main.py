import os
from main import export_envs, load_secrets


def test_export_envs_loads_env_file():
    export_envs("test")
    assert os.environ.get("APP_NAME") == "mlops_l1"
    assert os.environ.get("ENVIRONMENT") == "test"


def test_load_secrets_sets_env_vars(tmp_path):
    secrets_file = tmp_path / "secrets.yaml"
    secrets_file.write_text("SECRET_KEY: my-secret-value\n")
    load_secrets(str(secrets_file))
    assert os.environ.get("SECRET_KEY") == "my-secret-value"
