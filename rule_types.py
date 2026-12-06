"""规则类型与目标格式的唯一映射表。

仓库内所有“内部规则类型 <-> sing-box 字段 <-> Clash 类型”的转换都必须从这里读取，
禁止在解析器或导出器里各自维护一份映射。
"""

from types import MappingProxyType
from typing import Mapping, Tuple

# 内部规则类型的稳定顺序，决定合并后输出顺序。
RULE_TYPE_ORDER: Tuple[str, ...] = (
    "domain",
    "domain_suffix",
    "domain_keyword",
    "domain_regex",
    "ip_cidr",
    "ip_cidr6",
)

# sing-box 规则源 JSON 中可读取的字段。sing-box 统一用 ip_cidr 表达 v4/v6，
# 因此这里没有 ip_cidr6；解析后再按地址族拆成内部类型。
SINGBOX_PARSE_KEYS: Tuple[str, ...] = (
    "domain",
    "domain_suffix",
    "domain_keyword",
    "domain_regex",
    "ip_cidr",
)

# 内部类型 -> sing-box 输出字段。ip_cidr6 写回 ip_cidr，由 sing-box 自行区分地址族。
SINGBOX_FIELD_MAP: Mapping[str, str] = MappingProxyType(
    {
        "domain": "domain",
        "domain_suffix": "domain_suffix",
        "domain_keyword": "domain_keyword",
        "domain_regex": "domain_regex",
        "ip_cidr": "ip_cidr",
        "ip_cidr6": "ip_cidr",
    }
)

# 内部类型 -> Clash.Meta Classical 规则类型。
CLASH_FIELD_MAP: Mapping[str, str] = MappingProxyType(
    {
        "domain": "DOMAIN",
        "domain_suffix": "DOMAIN-SUFFIX",
        "domain_keyword": "DOMAIN-KEYWORD",
        "domain_regex": "DOMAIN-REGEX",
        "ip_cidr": "IP-CIDR",
        "ip_cidr6": "IP-CIDR6",
    }
)

# Clash 规则类型 -> 内部类型，供远程 Clash 规则解析使用。
CLASH_TYPE_MAP: Mapping[str, str] = MappingProxyType(
    {clash_type: rule_type for rule_type, clash_type in CLASH_FIELD_MAP.items()}
)
