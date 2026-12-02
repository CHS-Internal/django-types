from django.utils.functional import _StrOrPromise

MAX_IPV6_ADDRESS_LENGTH: int

def clean_ipv6_address(
    ip_str: str, unpack_ipv4: bool = False, error_message: _StrOrPromise = ..., max_length: int = 39
) -> str: ...
def is_valid_ipv6_address(ip_addr: str) -> bool: ...
