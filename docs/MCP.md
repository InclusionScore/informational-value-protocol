# MCP integration

Supported binding: MCP2025-11-25, JSON-RPC2.0 newline-delimited UTF-8 stdio. Launch `ivp-mcp` from an installed environment. No HTTP binding or production authentication layer is provided. The host chooses the executable and controls local process access; sharing it as a remote service requires a separate authenticated deployment design.

Illustrative host configuration; replace the executable path with your own environment:

```json
{"mcpServers":{"ivp":{"command":"/absolute/path/to/.venv/bin/ivp-mcp","args":[]}}}
```

Send initialize with protocolVersion, capabilities and clientInfo(name/version), then notifications/initialized. The server advertises tools only. Unsupported client versions receive the supported version; a client that cannot use it must disconnect. Ping is available before initialization. Read stdin until EOF to shut down. No sampling, roots, resources, prompts, tasks or agent-to-agent protocol support is claimed.

Tools:

- ivp_validate: `{ "bundle": <IVP bundle> }`
- ivp_trace: `{ "bundle": <IVP bundle>, "artifact_id": "urn:uuid:..." }`
- ivp_compare: `{ "bundle": <IVP bundle>, "left_id": "urn:uuid:...", "right_id": "urn:uuid:..." }`

Successful calls return text JSON plus structuredContent. Invalid bundle/query execution returns isError=true without echoing submitted content. Protocol errors use JSON-RPC errors (-32700 parse, -32600 invalid request, -32601 unknown method, -32602 invalid params); -32002 requires initialization. Unknown notifications are ignored. Extra tool fields, arbitrary paths and unrecognized tools are rejected. Messages larger than the bound receive an error and the session closes. The host should apply a total invocation/time budget; the process itself is local and sequential.

Tests include a real subprocess lifecycle/wire exchange and direct calls. Independent MCP host/official SDK interoperability has not been certified. The script contains no private-engine execution, shell tool, URL retrieval, database or credential interface.

References: https://modelcontextprotocol.io/specification/2025-11-25/basic/transports , https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle , https://modelcontextprotocol.io/specification/2025-11-25/server/tools
