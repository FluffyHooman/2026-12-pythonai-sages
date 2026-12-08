"""Tests for the passwd, shadow, and group data helpers."""

import importlib.util
from datetime import date
from pathlib import Path

import pytest


MODULE_PATH = Path(__file__).with_name("main.py")
SPEC = importlib.util.spec_from_file_location("document_main", MODULE_PATH)
document = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(document)


@pytest.mark.parametrize(
    ("value", "default", "expected"),
    [
        ("alice", None, "alice"),
        ("", None, None),
        ("", "unknown", "unknown"),
    ],
)
def test_asstr(value, default, expected):
    assert document.asstr(value, default) == expected


@pytest.mark.parametrize(
    ("value", "default", "expected"),
    [("1000", None, 1000), ("bad", None, None), ("bad", -1, -1)],
)
def test_asint(value, default, expected):
    assert document.asint(value, default) == expected


def test_asdate():
    assert document.asdate("1") == date(1970, 1, 2)
    assert document.asdate("bad", default=date.min) == date.min


def test_aslist():
    assert document.aslist("alice,bob") == ["alice", "bob"]
    assert document.aslist("", default=["none"]) == ["none"]
    assert document.aslist("") == []


def test_read(tmp_path):
    source = tmp_path / "data.txt"
    source.write_text("hello", encoding="utf-8")
    assert document.read(source) == "hello"


def test_asrecords():
    records = document.asrecords("# comment\nroot:x:0\n\n# second\n")
    assert records == [["root", "x", "0"]]


def test_asmember():
    groups = [
        {"name": "users", "members": ["alice", "bob"]},
        {"name": "staff", "members": ["alice"]},
    ]
    assert document.asmember(groups) == {
        "alice": {"groups_names": ["users", "staff"]},
        "bob": {"groups_names": ["users"]},
    }


def test_aslogins():
    assert document.aslogins([["alice", "x"], ["bob", "x"]]) == ["alice", "bob"]


@pytest.mark.parametrize(
    ("password", "locked", "algorithm", "salt", "hash_value"),
    [
        (" ", False, None, None, None),
        ("*", True, None, None, None),
        ("!!", True, None, None, None),
        ("!$1$abc$def", True, "md5crypt", "abc", "def"),
        ("$6$salt$hash", False, "sha512crypt", "salt", "hash"),
    ],
)
def test_aspassword(password, locked, algorithm, salt, hash_value):
    assert document.aspassword(password) == {
        "shadow_locked": locked,
        "shadow_algorithm": algorithm,
        "shadow_salt": salt,
        "shadow_hash": hash_value,
    }


def test_aspasswd():
    result = document.aspasswd(
        [["alice", "x", "1000", "1000", "Alice", "/home/alice", "/bin/bash"]]
    )
    assert result["alice"]["passwd_uid"] == 1000
    assert result["alice"]["passwd_home"] == "/home/alice"


def test_asgroups():
    result = document.asgroups([["users", "", "1001", "alice,bob"]])
    assert result == [
        {"name": "users", "password": None, "gid": 1001,
         "members": ["alice", "bob"]}
    ]


def test_asshadow():
    result = document.asshadow(
        [["alice", "$6$salt$hash", "1", "2", "7", "30", "100", "100", "reserved"]]
    )
    account = result["alice"]
    assert account["shadow_last_change"] == date(1970, 1, 2)
    assert account["shadow_min_age"] == 2
    assert account["shadow_algorithm"] == "sha512crypt"


def test_filter_accounts():
    passwd = {
        "root": {"passwd_uid": 0},
        "alice": {"passwd_uid": 1000},
    }
    shadow = {"alice": {"shadow_locked": False}}
    groups = {"alice": {"groups_names": ["users"]}}
    result = document.filter_accounts(
        ["root", "alice"], passwd, shadow, groups
    )
    assert result == [
        {
            "passwd_uid": 1000,
            "shadow_locked": False,
            "groups_names": ["users"],
        }
    ]


def test_main():
    result = document.main()
    assert len(result) == 6
    assert {account["passwd_login"] for account in result} == {
        "alice", "bob", "carol", "dave", "eve", "mallory"
    }
