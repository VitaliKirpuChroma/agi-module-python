import pathlib
import unittest

from agimodule.config import from_env


class ConfigTest(unittest.TestCase):
    def test_reads_the_environment(self):
        cfg = from_env({
            "AGI_MODULE_ID": "weather", "AGI_MODULE_PORT": "47411", "AGI_MODULE_KEY": "k",
            "AGI_MODULE_DATA": "/tmp/w", "AGI_MODULE_DIR": "/mods/weather",
            "AGI_URL": "http://127.0.0.1:8080", "AGI_SETTING_CITY": "Helsinki",
        })
        self.assertEqual(cfg.module_id, "weather")
        self.assertEqual(cfg.port, 47411)
        self.assertEqual(cfg.key, "k")
        self.assertEqual(cfg.data_dir, pathlib.Path("/tmp/w"))
        self.assertEqual(cfg.agi_url, "http://127.0.0.1:8080")
        self.assertEqual(cfg.settings, {"city": "Helsinki"})

    def test_defaults_when_run_alone(self):
        cfg = from_env({"AGI_MODULE_DIR": "/mods/hue-lights"})
        self.assertEqual(cfg.module_id, "hue-lights")
        self.assertEqual(cfg.port, 47400)
        self.assertEqual(cfg.key, "")
        self.assertEqual(cfg.data_dir, pathlib.Path("data"))


if __name__ == "__main__":
    unittest.main()
