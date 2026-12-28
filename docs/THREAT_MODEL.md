# Threat model

Scope: single trusted operator, bounded session-local graph, optional public synthetic demo. Not a production multi-tenant security system. Do not enter confidential data into a public or untrusted deployment.

| Threat | Control | Residual risk |
|---|---|---|
| Malformed or malicious text | Strict lengths, printable text validation, exactly three explicit fields, no evaluation or execution | User assertions may be false |
| HTML/JS injection | Native Streamlit text widgets and escaped Plotly hover/label strings; only constant developer CSS permits HTML | Frontend dependency bugs remain possible |
| Resource exhaustion | 120 entities, 250 edges, 500 provenance records, 40 relationships per batch, 8,192-character batch | Concurrent public sessions still consume host resources |
| Partial corruption | Stage mutations before committing; immutable records and copies for reads | No crash-durable storage |
| Cross-session leakage | No shared graph cache; per-session store | Provider administrators, compromised hosts, and dependency bugs outside scope |
| Unauthorized deletion | Explicit confirmation to clear; relationship deletion is operator-initiated | No authenticated roles or undo |
| False provenance | Preserve source labels and display them alongside edges | Does not authenticate evidence or verify facts |

No network service is contacted by the application for graph analysis. The hosted platform and dependency installation involve their own network and privacy considerations. Keep dependencies patched, restrict network exposure, and use only synthetic or public data on publicly accessible instances.
