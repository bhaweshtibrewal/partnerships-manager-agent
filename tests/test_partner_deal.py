"""Tests for partner_deal.py. Standard library only."""
import contextlib
import importlib.util
import io
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("partner_deal", ROOT / "skills/partnerships-manager-agent/scripts/partner_deal.py")
pd = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pd)


def run(line):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = pd.main(line.split("|"))
    return code, out.getvalue()


BASE = "--price|49|--margin|80%|--churn|5%"


def test_the_sum_by_hand():
    d = pd.deal(100, 0.8, 0.5, 3, commission=0.2, months=2)
    assert abs(d["before"] - (80 + 40 + 20)) < 1e-9 and abs(d["partner"] - (20 + 10)) < 1e-9 and abs(d["net"] - 110) < 1e-9, d


def test_a_reseller_who_takes_more_than_the_margin_is_refused():
    code, out = run("--price|49|--margin|45%|--churn|5%|--discount|50%")
    assert code == 1 and "DO NOT SIGN" in out and "you keep                  -34.69" in out, out


def test_break_even_commission_is_exact():
    top = pd.ceiling(49, 0.8, 0.05, 24, 12, 0)
    assert top == 1.0
    top = pd.ceiling(49, 0.8, 0.05, 24, 10 ** 6, 0)
    assert abs(top - 0.8) < 1e-9
    assert abs(pd.deal(49, 0.8, 0.05, 24, top, 10 ** 6)["net"]) < 1e-6


def test_a_bounty_names_the_month_it_is_paid_back():
    code, out = run(BASE + "|--bounty|100")
    assert code == 0 and "paid back in month        3" in out, out
    code, out = run(BASE + "|--bounty|2000")
    assert code == 1 and "DO NOT SIGN" in out, out


def test_too_few_customers_for_the_fixed_cost():
    code, out = run(BASE + "|--commission|30%|--months|12|--setup|1,000.50|--monthly-cost|49|--customers|2")
    assert code == 1 and "need 4 to cover the fixed cost" in out and "1,588.50" in out, out


def test_the_bad_case_is_said_when_it_is_a_loss():
    code, out = run(BASE + "|--commission|30%|--months|12|--monthly-cost|99|--customers|6")
    assert code == 0 and "only if it goes as you hope" in out, out


def test_no_churn_gives_three_rates_and_says_so():
    code, out = run("--price|49|--margin|80%|--commission|30%|--months|12")
    assert code == 0 and out.count("Customers leaving each month") == 3 and "none of them yours" in out, out


def test_hard_numbers():
    assert pd.number("1,234.50") == 1234.5 and pd.number("1.234,50 EUR") == 1234.5 and pd.number("$49") == 49
    assert pd.share("2.125%", "x") == 0.02125 and pd.share("0,3", "x") == 0.3 and pd.share("30", "x") == 0.3


def test_bad_input_is_exit_2():
    for line in ("--price|abc|--margin|80%|--bounty|5", "--price|0|--margin|80%|--bounty|5", "--price|49|--margin|180%|--bounty|5", "--price|49|--margin|80%",
                 BASE + "|--commission|30%", BASE + "|--commission|1|--months|12", BASE + "|--commission|30%|--months|0", BASE + "|--bounty|-5", "--price||--margin|80%|--bounty|5"):
        code, out = run(line)
        assert code == 2 and "partner_deal:" in out, (line, out)
