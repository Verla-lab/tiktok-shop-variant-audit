import io
import unittest

from src.audit import audit


def read(body):
    return audit(io.StringIO("product_id,variant_id,sku,stock\n" + body))


class Tests(unittest.TestCase):
    def test_missing_vs_zero(self):
        a, b = read("P,A,x,0\nP,B,y,")
        self.assertEqual((a["status"], a["stock"]), ("sold_out", 0))
        self.assertEqual((b["issues"], b["stock"]), (["missing_stock"], None))

    def test_collision_on_both_sides(self):
        rows = read("P,A,x,2\nQ,B,x,1")
        self.assertEqual([r["issues"] for r in rows], [["shared_sku"]] * 2)

    def test_missing_is_not_shared(self):
        self.assertEqual(
            read("P,A,,\nP,B,,0")[0]["issues"], ["missing_sku", "missing_stock"]
        )

    def test_bad_stock(self):
        for value in ("2.5", "-1", "NaN", "=1+1"):
            row = read("P,A,x," + value)[0]
            self.assertEqual(row["issues"], ["invalid_stock"])
            self.assertIsNone(row["stock"])

    def test_reject_bad_rows(self):
        for body in (
            "",
            "P,A,x,2\nP,A,y,1",
            ",A,x,2",
            "P,,x,2",
            "P,A,x",
            "P,A,x,3,4",
            "P,A,=SUM,3",
        ):
            with self.subTest(body=body), self.assertRaises(ValueError):
                read(body)

    def test_order_and_leading_zero(self):
        rows = read("Q,B,0002,7\nP,Z,001,3")
        self.assertEqual([r["sku"] for r in rows], ["001", "0002"])

    def test_invalid_header(self):
        with self.assertRaises(ValueError):
            audit(io.StringIO("sku,stock\nx,0"))

    def test_fixture(self):
        with open("examples/variants.csv", encoding="utf-8") as f:
            report = audit(f)
        self.assertEqual(
            [
                sum(r["status"] == x for r in report)
                for x in ("in_stock", "sold_out", "review")
            ],
            [3, 1, 4],
        )
