"""Tests for thread body cleaning."""

from freescout.utils import clean_thread_body

QUOTED = "<div>From: A<br>Sent: Friday<br>To: B<br>Hi, the site is broken</div>"


def test_strips_quoted_history():
    assert clean_thread_body(f"<p>Thanks!</p>{QUOTED}") == "<p>Thanks!</p>"


def test_keeps_forward_that_is_only_quoted_text():
    assert clean_thread_body(QUOTED) == QUOTED
