"""validated() returns only what a rule names, inside arrays too."""

import pytest

from venom_validator import Validator, validate


def test_keys_no_rule_names_are_left_out_of_a_nested_array():
    data = {"user": {"name": "Ada", "is_admin": True}, "other": 1}
    assert validate(data, {"user": "required|array", "user.name": "required|string"}) == {"user": {"name": "Ada"}}
    assert validate(data, {"user": "required", "user.name": "required|string"}) == {"user": {"name": "Ada"}}


def test_every_item_of_a_list_is_reduced_and_keeps_its_place():
    data = {"items": [{"id": 1, "price": 0}, {"price": 5}, {"id": 3, "note": "x"}]}
    assert validate(data, {"items": "array", "items.*.id": "integer"}) == {"items": [{"id": 1}, {}, {"id": 3}]}


def test_deeper_arrays_follow_the_same_rule():
    data = {"order": {"lines": [{"sku": "a", "meta": {"gift": True, "cost": 1}}], "total": 9}}
    rules = {"order": "array", "order.lines": "array", "order.lines.*.sku": "string", "order.lines.*.meta": "array"}
    assert validate(data, rules) == {"order": {"lines": [{"sku": "a", "meta": {"gift": True, "cost": 1}}]}}


def test_an_array_without_rules_for_its_fields_comes_back_whole():
    assert validate({"tags": ["a", "b"], "options": {"a": 1}}, {"tags": "array", "options": "array"}) == \
        {"tags": ["a", "b"], "options": {"a": 1}}
    assert validate({"tags": ["a", "b"]}, {"tags": "array", "tags.*": "string"}) == {"tags": ["a", "b"]}
    assert validate({"items": []}, {"items": "present|array", "items.*.id": "integer"}) == {"items": []}
    assert validate({"user": None}, {"user": "nullable|array", "user.name": "string"}) == {"user": None}


@pytest.fixture
def everyKey():
    Validator.includeUnvalidatedArrayKeys()
    yield
    Validator.includeUnvalidatedArrayKeys(False)


def test_an_app_can_ask_for_every_key(everyKey):
    data = {"user": {"name": "Ada", "is_admin": True}}
    assert validate(data, {"user": "array", "user.name": "string"}) == data
