import ast
import unittest
import subprocess
import sys

from pathlib import Path


GENERATOR = (
    Path(__file__).resolve().parent.parent
    / "scripts"
    / "generate_resource_from_table.py"
)


def read_configuration(name):
    source = GENERATOR.read_text(encoding="utf-8-sig")
    tree = ast.parse(source)

    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    if target.id == name:
                        return ast.literal_eval(node.value)

    raise AssertionError(f"Configuration not found: {name}")


class API300SecurityTests(unittest.TestCase):

    def test_authorized_resources(self):
        allowed = read_configuration("ALLOWED_RESPONSE_FIELDS")

        self.assertIn("users", allowed)
        self.assertIn("roles", allowed)

    def test_unauthorized_resource(self):
        allowed = read_configuration("ALLOWED_RESPONSE_FIELDS")

        self.assertNotIn("carriers", allowed)

    def test_authorized_nested_collections(self):
        allowed = read_configuration("ALLOWED_NESTED_FIELDS")

        expected = {
            "users",
            "role_permissions",
            "sessions",
            "user_permissions",
            "login_events",
            "mfa_methods",
            "access_review_items",
            "sod_violations",
        }

        for table in expected:
            with self.subTest(table=table):
                self.assertIn(table, allowed)
                self.assertTrue(allowed[table])

    def test_unauthorized_nested_collections(self):
        allowed = read_configuration("ALLOWED_NESTED_FIELDS")

        unauthorized = {
            "products",
            "orders",
            "payments",
        }

        for table in unauthorized:
            with self.subTest(table=table):
                self.assertNotIn(table, allowed)

    def test_session_token_excluded(self):
        allowed = read_configuration("ALLOWED_NESTED_FIELDS")

        self.assertNotIn(
            "session_token",
            allowed["sessions"]
        )
    def test_generator_blocks_unauthorized_resource(self):
        result = subprocess.run(
            [
                sys.executable,
                str(GENERATOR),
                "carriers",
                "Carrier",
            ],
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 1)
        self.assertIn(
            "no tiene campos de respuesta autorizados",
            result.stdout,
        )
        self.assertIn(
            "Generacion cancelada por seguridad",
            result.stdout,
        )


    def test_nested_authorization_guards(self):
        source = GENERATOR.read_text(encoding="utf-8-sig")
        tree = ast.parse(source)

        guarded_collections = {
            "child_collection_queries",
            "collection_nested_schema_lines",
            "collection_relationship_lines",
        }

        found = set()

        for node in ast.walk(tree):
            if not isinstance(node, ast.If):
                continue

            condition = node.test

            if not isinstance(condition, ast.Compare):
                continue

            if not isinstance(condition.left, ast.Name):
                continue

            if condition.left.id != "child_table":
                continue

            if len(condition.ops) != 1:
                continue

            if not isinstance(condition.ops[0], ast.NotIn):
                continue

            if len(condition.comparators) != 1:
                continue

            comparator = condition.comparators[0]

            if not isinstance(comparator, ast.Name):
                continue

            if comparator.id != "ALLOWED_NESTED_FIELDS":
                continue

            if not any(
                isinstance(child, ast.Continue)
                for child in node.body
            ):
                continue

            for parent in ast.walk(tree):
                if not isinstance(parent, (ast.For, ast.While)):
                    continue

                if node not in list(ast.walk(parent)):
                    continue

                for child in ast.walk(parent):
                    if not isinstance(child, ast.Call):
                        continue

                    function = child.func

                    if not isinstance(function, ast.Attribute):
                        continue

                    if function.attr != "append":
                        continue

                    if not isinstance(function.value, ast.Name):
                        continue

                    if function.value.id in guarded_collections:
                        found.add(function.value.id)

        self.assertEqual(found, guarded_collections)

if __name__ == "__main__":
    unittest.main()
