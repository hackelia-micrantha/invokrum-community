from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github" / "workflows" / "publish-existing-release.yml"


class PublishExistingReleaseContractTests(unittest.TestCase):
    def test_draft_binary_publication_workflow_is_retired(self) -> None:
        self.assertFalse(WORKFLOW.exists())


if __name__ == "__main__":
    unittest.main()
