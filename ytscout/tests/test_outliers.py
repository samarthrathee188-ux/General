import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import outliers as O, topics as T   # noqa: E402

BOOK = [{"slug": "04", "keywords": ["Mariana Trench"]}]
row = lambda title, minutes=20, **k: dict(title=title, minutes=minutes, id=title[:5], channel=k.get("ch", "c"), channel_id=k.get("ch", "c"), views=k.get("views", 500_000))


def test_used_subjects_games_and_shorts_are_left_out():
    assert O.keep(row("How he survived on the ice for a year"), BOOK)
    assert not O.keep(row("What lives in the MARIANA TRENCH"), BOOK)
    assert not O.keep(row("The best survival game of the year"), BOOK)
    assert not O.keep(row("How he survived on the ice", 3), BOOK)


def test_a_hit_is_measured_against_its_own_channel(monkeypatch):
    found = [row("How he survived the ice", ch="small", views=300_000), row("What happened to the ship", ch="giant", views=9_000_000), row("The man who did it all", ch="foreign", views=5_000_000)]
    monkeypatch.setattr(O, "ledger", lambda: BOOK)
    monkeypatch.setattr(O.T, "search", lambda *a: [dict(r) for r in found])
    monkeypatch.setattr(O, "usual", lambda c, i="": {"small": (10_000, .9), "giant": (8_000_000, 1.0), "foreign": (1_000, .1)}[c])
    monkeypatch.setattr(O.T, "subscribers", lambda c: 5_000)
    got = O.find(["x"])
    assert [r["channel"] for r in got] == ["small"] and got[0]["times"] == 30.0 and got[0]["subscribers"] == 5_000


def test_the_measured_score_rewards_small_channels():
    d = dict(year_over_300k=0, year_best=150_000, month_over_50k=0, over_1m=0)
    many = T.measured({**d, "year": [dict(views=2_000_000, subs=5_000, title="a")] * 6})[0]
    big = T.measured({**d, "year": [dict(views=2_000_000, subs=5_000_000, title="a")] * 6})[0]
    assert many - big == 30.0


def test_songs_and_clips_on_a_famous_name_are_not_demand():
    d = dict(year_over_300k=0, year_best=1, month_over_50k=0, over_1m=0)
    v = lambda t: dict(views=2_000_000, subs=5_000, title=t)
    assert T.measured({**d, "year": [v("Bastille - Pompeii (Official Video)"), v("Pompeii movie clip")]})[0] == 0
    assert T.measured({**d, "year": [v("The last day of Pompeii")]})[0] > 15
