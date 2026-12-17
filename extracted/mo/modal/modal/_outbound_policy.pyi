import collections.abc
import modal.secret
import modal.types
import modal_proto.api_pb2
import typing

def _is_valid_domain(domain: str) -> bool:
    """Whether `domain` is a domain name, a `*.`-prefixed wildcard domain, or a bare `*`."""
    ...

def _is_valid_header_name(name: str) -> bool: ...
def _header_value_has_invalid_chars(value: str) -> bool: ...
def _template_references_key(template: str) -> bool:
    """Whether a header value template references a `$KEY`."""
    ...

_RouteKind = typing.Literal["tls", "https", "ip", "any"]

class _RouteHeaderReplacement:
    """_RouteHeaderReplacement(headers: 'dict[str, str]', secret: '_Secret | None', unknown_keys: 'tuple[str, ...]' = ())"""

    headers: dict[str, str]
    secret: typing.Optional[modal.secret._Secret]
    unknown_keys: tuple[str, ...]

    def __init__(
        self, headers: dict[str, str], secret: typing.Optional[modal.secret._Secret], unknown_keys: tuple[str, ...] = ()
    ) -> None:
        """Initialize self.  See help(type(self)) for accurate signature."""
        ...

    def __repr__(self):
        """Return repr(self)."""
        ...

    def __eq__(self, other):
        """Return self==value."""
        ...

    def __setattr__(self, name, value):
        """Implement setattr(self, name, value)."""
        ...

    def __delattr__(self, name):
        """Implement delattr(self, name)."""
        ...

    def __hash__(self):
        """Return hash(self)."""
        ...

def _string_list(value: collections.abc.Sequence[str], arg_name: str) -> tuple[str, ...]: ...
def _normalize_header_replacement(replacement: modal.types.OutboundHeaderReplacement) -> _RouteHeaderReplacement:
    """Check the shape and types of a header replacement. The values are checked by `_validate`."""
    ...

class _OutboundRoute:
    """A route in an `OutboundPolicy`: which outbound traffic it matches.

    Create routes with the `OutboundRoute.tls`, `OutboundRoute.https`,
    `OutboundRoute.ip` and `OutboundRoute.any` factories. Traffic a route
    matches goes to its original destination, except that the `any` route can
    block what it matches. Routes are immutable: `block()` returns a new route.

    Examples:
        ```python
        import modal

        # Allow TLS connections to a domain and its subdomains.
        modal.OutboundRoute.tls(domains=["example.com", "*.example.com"])

        # Block everything no earlier route matched.
        modal.OutboundRoute.any().block()
        ```
    """

    _kind: typing.Literal["tls", "https", "ip", "any"]
    _domains: tuple[str, ...]
    _cidrs: tuple[str, ...]
    _header_replacements: tuple[_RouteHeaderReplacement, ...]
    _block: bool

    def __init__(self, *args, **kwargs):
        """mdmd:hidden"""
        ...

    @classmethod
    def _new(
        cls,
        kind: typing.Literal["tls", "https", "ip", "any"],
        *,
        domains: tuple[str, ...] = (),
        cidrs: tuple[str, ...] = (),
        header_replacements: tuple[_RouteHeaderReplacement, ...] = (),
        block: bool = False,
    ) -> _OutboundRoute: ...
    def __repr__(self) -> str:
        """Return repr(self)."""
        ...

    @classmethod
    def tls(cls, *, domains: collections.abc.Sequence[str]) -> _OutboundRoute:
        """Match connections that carry TLS from the first byte to one of `domains`, on tcp/443.

        Connections are matched by the domain the client requests during the TLS
        handshake (SNI). TLS routes never decrypt traffic: the connection's
        contents are passed through as-is. Traffic to these domains on other
        ports or transports isn't matched by this route.

        Args:
            domains: Domains to match. A `*.` prefix matches subdomains at any
                depth but not the domain itself: `*.example.com` matches
                `a.example.com` and `a.b.example.com`, not `example.com`. A bare
                `"*"` matches all domains.
        """
        ...

    @classmethod
    def https(
        cls,
        *,
        domains: collections.abc.Sequence[str],
        header_replacements: typing.Optional[collections.abc.Sequence[modal.types.OutboundHeaderReplacement]] = None,
    ) -> _OutboundRoute:
        """Match HTTPS connections to one of `domains`, on tcp/443.

        HTTPS routes always decrypt traffic, which requires the policy to be
        created with `allow_tls_decryption=True`, even when the route has no
        header replacements. Requests whose `Host` header doesn't match the domain
        requested for the connection are refused. Traffic to these domains on
        other ports or transports isn't matched by this route.

        Header values support templating with keys in a replacement's `secret`:
        a `$`-prefixed key name in the secret is replaced with the secret value.
        Literal `$` characters are written `$$`. Secret values never enter the
        Sandbox: they are injected into matching requests outside the container.

        Args:
            domains: Domains to match. A `*.` prefix matches subdomains at any
                depth but not the domain itself: `*.example.com` matches
                `a.example.com` and `a.b.example.com`, not `example.com`. A bare
                `"*"` matches all domains.
            header_replacements: Headers to set on matching requests, in public
                beta. Each entry is a dict with a `headers` key (header name ->
                value template) and an optional `secret` key: a Secret whose
                keys the header values may reference. A named Secret (e.g. from
                `Secret.from_name`) is looked up when the policy is applied. The
                values of a Secret from `Secret.from_dict` are sent with the
                policy and aren't stored. Persistent Sandboxes and Sandboxes
                with a GPU or PTY don't support them.
                Each header is set on every matching request, so the request
                has exactly one header with that name and the given value.
                Copies the request already has are removed, whatever their
                case, and the header is added if the request has none. A route
                can set each header name only once, ignoring case.

        Examples:
            ```python
            secret = modal.Secret.from_name("api-token")

            route = modal.OutboundRoute.https(
                domains=["api.example.com"],
                header_replacements=[
                    {"secret": secret, "headers": {"Authorization": "Bearer $API_TOKEN"}},
                ],
            )
            ```
        """
        ...

    @classmethod
    def ip(cls, *, cidrs: collections.abc.Sequence[str]) -> _OutboundRoute:
        """Match all traffic to one of `cidrs`, on any transport and port.

        Args:
            cidrs: CIDR ranges to match, e.g. `"203.0.113.0/24"`.
        """
        ...

    @classmethod
    def any(cls) -> _OutboundRoute:
        """Match all traffic that no earlier route in the policy matched.

        Every `OutboundPolicy` needs exactly one `any` route, as its last
        route. Without a redirect, the traffic it matches goes to its original
        destination; call `.block()` on the route to block it instead.
        """
        ...

    def block(self) -> _OutboundRoute:
        """Return a new route that blocks the traffic it matches.

        Only `OutboundRoute.any()` supports `block()`.
        """
        ...

    def _validate(self, *, allow_tls_decryption: bool) -> None: ...

class _OutboundPolicy:
    """Routes that control where outbound network traffic from a Sandbox goes.

    A policy is an ordered list of `OutboundRoute`s. Each outbound connection is
    handled by the first route that matches it, and goes to its original
    destination. The last route must be `OutboundRoute.any()`, which matches
    everything no earlier route matched and either lets it through or, with
    `.block()`, blocks it.

    A policy ending in `.block()` will filter DNS: Requests get NXDOMAIN unless
    a `tls` or `https` route matches the name.

    Examples:
        ```python
        import modal

        secret = modal.Secret.from_name("api-token")

        policy = modal.OutboundPolicy(
            allow_tls_decryption=True,
            routes=[
                # Inject a secret-backed header into HTTPS requests.
                modal.OutboundRoute.https(
                    domains=["api.example.com"],
                    header_replacements=[{"secret": secret, "headers": {"Authorization": "Bearer $API_TOKEN"}}],
                ),
                # Allow TLS connections to these domains.
                modal.OutboundRoute.tls(domains=["github.com", "*.github.com", "pypi.org"]),
                # Allow all traffic to a CIDR range.
                modal.OutboundRoute.ip(cidrs=["203.0.113.0/24"]),
                # Block everything else.
                modal.OutboundRoute.any().block(),
            ],
        )

        sb = modal.Sandbox.create(app=app, outbound_policy=policy)
        ```
    """

    _allow_tls_decryption: bool
    _routes: tuple[_OutboundRoute, ...]

    def __init__(self, *, allow_tls_decryption: bool = False, routes: collections.abc.Sequence[_OutboundRoute]):
        """Create an outbound policy.

        Args:
            allow_tls_decryption: Allow Modal to decrypt the Sandbox's TLS traffic on
                routes that need it, by generating a certificate authority for the
                Sandbox and attempting to make the Sandbox trust it. Decrypts nothing
                on its own. Required by HTTPS routes. Fixed when the Sandbox is created.
                Sandboxes that allow TLS decryption don't support memory snapshots.
            routes: Ordered routes; the first route that matches a connection
                handles it. Must end with `OutboundRoute.any()`.
        """
        ...

    def _validate(self) -> None:
        """Check the policy, raising `InvalidError` on the first violation found."""
        ...

    def _referenced_secrets(self) -> list[modal.secret._Secret]:
        """Deduplicated list of secrets referenced by header replacements."""
        ...

    def _secrets(self) -> list[modal.secret._Secret]:
        """Named secrets referenced by header replacements, which must be hydrated before `_to_proto`."""
        ...

    def _ephemeral_secret_refs(self) -> dict[modal.secret._Secret, str]:
        """A ref for each `Secret.from_dict` Secret, whose values are sent with the policy."""
        ...

    def _ephemeral_secrets(self) -> dict[str, modal_proto.api_pb2.StringMap]:
        """Values of the policy's `Secret.from_dict` Secrets, keyed by ref."""
        ...

    def _to_proto(self) -> modal_proto.api_pb2.OutboundPolicy:
        """Convert to the wire format. Named secrets must be hydrated first."""
        ...

def _validate_outbound_policy_compatibility(
    outbound_policy: typing.Optional[_OutboundPolicy],
    *,
    block_network: bool,
    outbound_cidr_allowlist: typing.Optional[collections.abc.Sequence[str]],
    outbound_domain_allowlist: typing.Optional[collections.abc.Sequence[str]],
    experimental_outbound_policy: typing.Any,
) -> None:
    """Reject Sandbox options that conflict with `outbound_policy`."""
    ...

class OutboundRoute:
    """A route in an `OutboundPolicy`: which outbound traffic it matches.

    Create routes with the `OutboundRoute.tls`, `OutboundRoute.https`,
    `OutboundRoute.ip` and `OutboundRoute.any` factories. Traffic a route
    matches goes to its original destination, except that the `any` route can
    block what it matches. Routes are immutable: `block()` returns a new route.

    Examples:
        ```python
        import modal

        # Allow TLS connections to a domain and its subdomains.
        modal.OutboundRoute.tls(domains=["example.com", "*.example.com"])

        # Block everything no earlier route matched.
        modal.OutboundRoute.any().block()
        ```
    """

    _kind: typing.Literal["tls", "https", "ip", "any"]
    _domains: tuple[str, ...]
    _cidrs: tuple[str, ...]
    _header_replacements: tuple[_RouteHeaderReplacement, ...]
    _block: bool

    def __init__(self, *args, **kwargs):
        """mdmd:hidden"""
        ...

    @classmethod
    def _new(
        cls,
        kind: typing.Literal["tls", "https", "ip", "any"],
        *,
        domains: tuple[str, ...] = (),
        cidrs: tuple[str, ...] = (),
        header_replacements: tuple[_RouteHeaderReplacement, ...] = (),
        block: bool = False,
    ) -> OutboundRoute: ...
    def __repr__(self) -> str: ...
    @classmethod
    def tls(cls, *, domains: collections.abc.Sequence[str]) -> OutboundRoute:
        """Match connections that carry TLS from the first byte to one of `domains`, on tcp/443.

        Connections are matched by the domain the client requests during the TLS
        handshake (SNI). TLS routes never decrypt traffic: the connection's
        contents are passed through as-is. Traffic to these domains on other
        ports or transports isn't matched by this route.

        Args:
            domains: Domains to match. A `*.` prefix matches subdomains at any
                depth but not the domain itself: `*.example.com` matches
                `a.example.com` and `a.b.example.com`, not `example.com`. A bare
                `"*"` matches all domains.
        """
        ...

    @classmethod
    def https(
        cls,
        *,
        domains: collections.abc.Sequence[str],
        header_replacements: typing.Optional[collections.abc.Sequence[modal.types.OutboundHeaderReplacement]] = None,
    ) -> OutboundRoute:
        """Match HTTPS connections to one of `domains`, on tcp/443.

        HTTPS routes always decrypt traffic, which requires the policy to be
        created with `allow_tls_decryption=True`, even when the route has no
        header replacements. Requests whose `Host` header doesn't match the domain
        requested for the connection are refused. Traffic to these domains on
        other ports or transports isn't matched by this route.

        Header values support templating with keys in a replacement's `secret`:
        a `$`-prefixed key name in the secret is replaced with the secret value.
        Literal `$` characters are written `$$`. Secret values never enter the
        Sandbox: they are injected into matching requests outside the container.

        Args:
            domains: Domains to match. A `*.` prefix matches subdomains at any
                depth but not the domain itself: `*.example.com` matches
                `a.example.com` and `a.b.example.com`, not `example.com`. A bare
                `"*"` matches all domains.
            header_replacements: Headers to set on matching requests, in public
                beta. Each entry is a dict with a `headers` key (header name ->
                value template) and an optional `secret` key: a Secret whose
                keys the header values may reference. A named Secret (e.g. from
                `Secret.from_name`) is looked up when the policy is applied. The
                values of a Secret from `Secret.from_dict` are sent with the
                policy and aren't stored. Persistent Sandboxes and Sandboxes
                with a GPU or PTY don't support them.
                Each header is set on every matching request, so the request
                has exactly one header with that name and the given value.
                Copies the request already has are removed, whatever their
                case, and the header is added if the request has none. A route
                can set each header name only once, ignoring case.

        Examples:
            ```python
            secret = modal.Secret.from_name("api-token")

            route = modal.OutboundRoute.https(
                domains=["api.example.com"],
                header_replacements=[
                    {"secret": secret, "headers": {"Authorization": "Bearer $API_TOKEN"}},
                ],
            )
            ```
        """
        ...

    @classmethod
    def ip(cls, *, cidrs: collections.abc.Sequence[str]) -> OutboundRoute:
        """Match all traffic to one of `cidrs`, on any transport and port.

        Args:
            cidrs: CIDR ranges to match, e.g. `"203.0.113.0/24"`.
        """
        ...

    @classmethod
    def any(cls) -> OutboundRoute:
        """Match all traffic that no earlier route in the policy matched.

        Every `OutboundPolicy` needs exactly one `any` route, as its last
        route. Without a redirect, the traffic it matches goes to its original
        destination; call `.block()` on the route to block it instead.
        """
        ...

    def block(self) -> OutboundRoute:
        """Return a new route that blocks the traffic it matches.

        Only `OutboundRoute.any()` supports `block()`.
        """
        ...

    def _validate(self, *, allow_tls_decryption: bool) -> None: ...

class OutboundPolicy:
    """Routes that control where outbound network traffic from a Sandbox goes.

    A policy is an ordered list of `OutboundRoute`s. Each outbound connection is
    handled by the first route that matches it, and goes to its original
    destination. The last route must be `OutboundRoute.any()`, which matches
    everything no earlier route matched and either lets it through or, with
    `.block()`, blocks it.

    A policy ending in `.block()` will filter DNS: Requests get NXDOMAIN unless
    a `tls` or `https` route matches the name.

    Examples:
        ```python
        import modal

        secret = modal.Secret.from_name("api-token")

        policy = modal.OutboundPolicy(
            allow_tls_decryption=True,
            routes=[
                # Inject a secret-backed header into HTTPS requests.
                modal.OutboundRoute.https(
                    domains=["api.example.com"],
                    header_replacements=[{"secret": secret, "headers": {"Authorization": "Bearer $API_TOKEN"}}],
                ),
                # Allow TLS connections to these domains.
                modal.OutboundRoute.tls(domains=["github.com", "*.github.com", "pypi.org"]),
                # Allow all traffic to a CIDR range.
                modal.OutboundRoute.ip(cidrs=["203.0.113.0/24"]),
                # Block everything else.
                modal.OutboundRoute.any().block(),
            ],
        )

        sb = modal.Sandbox.create(app=app, outbound_policy=policy)
        ```
    """

    _allow_tls_decryption: bool
    _routes: tuple[OutboundRoute, ...]

    def __init__(self, *, allow_tls_decryption: bool = False, routes: collections.abc.Sequence[OutboundRoute]):
        """Create an outbound policy.

        Args:
            allow_tls_decryption: Allow Modal to decrypt the Sandbox's TLS traffic on
                routes that need it, by generating a certificate authority for the
                Sandbox and attempting to make the Sandbox trust it. Decrypts nothing
                on its own. Required by HTTPS routes. Fixed when the Sandbox is created.
                Sandboxes that allow TLS decryption don't support memory snapshots.
            routes: Ordered routes; the first route that matches a connection
                handles it. Must end with `OutboundRoute.any()`.
        """
        ...

    def _validate(self) -> None:
        """Check the policy, raising `InvalidError` on the first violation found."""
        ...

    def _referenced_secrets(self) -> list[modal.secret.Secret]:
        """Deduplicated list of secrets referenced by header replacements."""
        ...

    def _secrets(self) -> list[modal.secret.Secret]:
        """Named secrets referenced by header replacements, which must be hydrated before `_to_proto`."""
        ...

    def _ephemeral_secret_refs(self) -> dict[modal.secret.Secret, str]:
        """A ref for each `Secret.from_dict` Secret, whose values are sent with the policy."""
        ...

    def _ephemeral_secrets(self) -> dict[str, modal_proto.api_pb2.StringMap]:
        """Values of the policy's `Secret.from_dict` Secrets, keyed by ref."""
        ...

    def _to_proto(self) -> modal_proto.api_pb2.OutboundPolicy:
        """Convert to the wire format. Named secrets must be hydrated first."""
        ...
