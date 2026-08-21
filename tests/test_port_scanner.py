import pytest

from port_scanner import parse_ports, scan_port


# =========================
# Port parsing tests
# =========================

def test_single_port():
    assert parse_ports("80") == [80]


def test_multiple_ports():
    assert parse_ports("22,80,443") == [
        22,
        80,
        443
    ]


def test_port_range():
    assert parse_ports("80-83") == [
        80,
        81,
        82,
        83
    ]


def test_mixed_ports():
    assert parse_ports("22,80-82,443") == [
        22,
        80,
        81,
        82,
        443
    ]


def test_duplicate_ports():
    assert parse_ports("80,80,443,443") == [
        80,
        443
    ]


# =========================
# Invalid input tests
# =========================

def test_invalid_low_port():
    with pytest.raises(ValueError):
        parse_ports("0")


def test_invalid_high_port():
    with pytest.raises(ValueError):
        parse_ports("65536")


def test_empty_port():
    with pytest.raises(ValueError):
        parse_ports("")


# =========================
# Scanner tests
# =========================

def test_open_port():
    result = scan_port(
        "127.0.0.1",
        8080,
        timeout=1,
        banner=False
    )

    assert result.state == "open"
    assert result.port == 8080


def test_closed_port():
    result = scan_port(
        "127.0.0.1",
        65534,
        timeout=0.5,
        banner=False
    )

    assert result.state == "closed"
    assert result.port == 65534
