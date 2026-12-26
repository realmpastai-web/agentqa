import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def subprocess_runs_without_check(source):
    bad = []
    for node in ast.walk(ast.parse(source)):
        is_run = (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "run"
            and isinstance(node.func.value, ast.Name)
            and node.func.value.id == "subprocess"
        )
        if is_run and not any(k.arg == "check" and getattr(k.value, "value", None) is True for k in node.keywords):
            bad.append(node.lineno)
    return bad


class FailLoudlyTests(unittest.TestCase):
    def test_every_subprocess_run_in_scripts_uses_check_true(self):
        for name in ("update.py", "build.py"):
            with self.subTest(script=name):
                self.assertEqual(subprocess_runs_without_check((ROOT / name).read_text()), [])

    def test_rule_flags_the_unchecked_build_call_from_main(self):
        old_line = "subprocess.run(['python3',f'{R}/build.py'])"
        self.assertEqual(subprocess_runs_without_check("import subprocess\n" + old_line), [2])

    def test_pages_workflow_does_not_swallow_failures(self):
        text = (ROOT / ".github/workflows/pages.yml").read_text()
        swallowed = [n for n, line in enumerate(text.splitlines(), 1) if "git push" in line and "|| true" in line]
        self.assertEqual(swallowed, [])


if __name__ == "__main__":
    unittest.main()
