import importlib.util,json,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("descriptions",ROOT/"scripts/render_document_rule_descriptions.py")
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
class RuleDescriptionTests(unittest.TestCase):
    def test_reproducible(self):
        self.assertEqual(mod.render(),(ROOT/mod.OUTPUT).read_text())
    def test_source_drift_fails(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/mod.SOURCE).write_text("changed")
            with self.assertRaisesRegex(ValueError,"Guide changed"):mod.render(root)
    def test_not_exported(self):
        config=json.loads((ROOT/"huggingface/export-config.json").read_text())
        for key in ("source_files","document_files"):self.assertNotIn(mod.OUTPUT,config[key])
