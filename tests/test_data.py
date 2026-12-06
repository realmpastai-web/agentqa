import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OSI_SPDX = ("Apache-2.0", "MIT", "AGPL-3.0", "GPL-3.0", "LGPL-3.0", "BSD-3-Clause", "BSD-2-Clause", "ISC", "MPL-2.0")
LICENSE_ID = re.compile(r"^([A-Za-z0-9.+-]+)")


def license_problems(tools):
    problems = []
    for tool in tools:
        slug = tool["slug"]
        license_text = tool.get("license", "")
        spdx = LICENSE_ID.match(license_text)
        spdx = spdx.group(1) if spdx else ""
        if tool["open_source"] is True and spdx not in OSI_SPDX:
            problems.append(f"{slug}: open_source is true but license {license_text!r} does not start with one of {OSI_SPDX}")
        if tool["open_source"] is not True and spdx in OSI_SPDX:
            problems.append(f"{slug}: open_source is {tool['open_source']!r} but license starts with OSI id {spdx}")
    return problems


class DataTests(unittest.TestCase):
    def test_open_source_claims_name_an_osi_license(self):
        tools = json.loads((ROOT / "data/tools.json").read_text())
        self.assertEqual(license_problems(tools), [])

    def test_rule_flags_the_autonoma_mistake_fixed_in_e2af4ce(self):
        before_fix = {"slug": "autonoma", "open_source": True}
        self.assertEqual(len(license_problems([before_fix])), 1)


if __name__ == "__main__":
    unittest.main()
