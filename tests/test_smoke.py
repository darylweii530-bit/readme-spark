import importlib


def test_generated_cli_scores_text():
    module = importlib.import_module("readme_spark.__main__")
    score, actions = module.score_text("# Demo\n\n```bash\npython -m demo\n```\n\nLicense: MIT\n")
    assert score >= 65
    assert isinstance(actions, list)
