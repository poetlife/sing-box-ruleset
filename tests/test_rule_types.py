from rule_types import (
    CLASH_FIELD_MAP,
    CLASH_TYPE_MAP,
    RULE_TYPE_ORDER,
    SINGBOX_FIELD_MAP,
    SINGBOX_PARSE_KEYS,
)


def test_rule_type_maps_cover_all_internal_types():
    assert set(SINGBOX_FIELD_MAP) == set(RULE_TYPE_ORDER)
    assert set(CLASH_FIELD_MAP) == set(RULE_TYPE_ORDER)
    assert len(set(CLASH_FIELD_MAP.values())) == len(RULE_TYPE_ORDER)


def test_clash_type_map_is_reverse_of_field_map():
    assert dict(CLASH_TYPE_MAP) == {value: key for key, value in CLASH_FIELD_MAP.items()}
    assert CLASH_TYPE_MAP["IP-CIDR"] == "ip_cidr"
    assert CLASH_TYPE_MAP["IP-CIDR6"] == "ip_cidr6"


def test_singbox_maps_ipv6_to_ip_cidr():
    assert SINGBOX_FIELD_MAP["ip_cidr"] == "ip_cidr"
    assert SINGBOX_FIELD_MAP["ip_cidr6"] == "ip_cidr"


def test_singbox_parse_keys_are_known_rule_types():
    assert set(SINGBOX_PARSE_KEYS) <= set(RULE_TYPE_ORDER)
    assert "ip_cidr" in SINGBOX_PARSE_KEYS
    assert "ip_cidr6" not in SINGBOX_PARSE_KEYS
