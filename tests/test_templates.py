from pathlib import Path


def test_bucket_is_locked_down():
    text = Path("infra/artifacts-bucket.yaml").read_text()
    for rule in ("SSEAlgorithm: AES256", "BlockPublicAcls: true", "RestrictPublicBuckets: true",
                 "Status: Enabled", "aws:SecureTransport"):
        assert rule in text


def test_workflow_uses_least_privilege():
    assert "contents: read" in Path("workflow-templates/python-ci.yml").read_text()
