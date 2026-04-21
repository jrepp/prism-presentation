# Demo 1: Multi-Namespace Isolation

**Duration**: ~2 minutes
**Pattern**: KeyValue, Producer
**Backends**: MemStore, Redis (configurable)
**Status**: Demo script complete, shows structure with stub operations

## Overview

This demo showcases Prism's namespace isolation capabilities - the foundation for secure multi-tenancy and team data segregation.

**Note**: This demo currently demonstrates the script structure and UI. The Python client SDK has stub implementations (gRPC calls return mock data). Full functionality requires a running Prism proxy, which is pending proxy-launcher integration (POC 5).

## What It Demonstrates

1. **KeyValue Namespace Isolation**
   - Same keys in different namespaces don't conflict
   - Perfect tenant isolation (Alice vs Bob)
   - Shared services namespace pattern

2. **Producer Namespace Isolation**
   - Team-specific message streams
   - Engineering, Marketing, Sales events segregated
   - No cross-team event pollution

3. **Multi-Pattern Usage**
   - Single namespace with multiple patterns
   - KeyValue (caching) + Producer (events)
   - Unified namespace for related operations

4. **High-Density Multi-Tenant Performance**
   - 100,000 writes (10,000 per tenant across 10 tenants)
   - Threaded per-tenant readbacks with pub/sub coordination
   - Key/namespace correspondence validation
   - Linear scalability with comprehensive statistics

## Prerequisites

### Required
- Prism proxy running on `localhost:8980`
- Python 3.10+ (managed by `uv`)
- Test infrastructure (Redis, NATS, etc.)

### Setup
```bash
# Start test infrastructure
task test:infra-up

# Verify proxy is running (when available)
# For now, the demo shows the code structure
```

## Running the Demo

### Rich TUI Version (Recommended)
```bash
# Jupyter-style stacking UI with animations (requires terminal with 256 colors)
task demo-multi-namespace

# Or run directly
uv run docs-demo/demo1/multi_namespace_demo_rich.py
```

Features:
- Jupyter-style stacking interface (panels persist vertically)
- Animated progress bars with spinners
- Syntax-highlighted JSON panels
- Live statistics tables
- Smooth transitions between sections
- Professional presentation mode
- Easy to scroll back and review previous sections

### Classic Terminal Version
```bash
# Traditional colored terminal output
task demo-multi-namespace-classic

# Or run directly
uv run docs-demo/demo1/multi_namespace_demo.py
```

Both versions:
1. Run 4 sequential demos with pauses between each
2. Display key takeaways after each section
3. Currently show demo structure with stub operations (full functionality pending proxy integration)
4. Require Prism proxy running on localhost:8980 for full functionality

### Individual Demos

To run a specific demo section, modify the script or use:
```python
# In Python REPL
import sys
sys.path.insert(0, 'clients/python/src')
from multi_namespace_demo import demo_1_keyvalue_isolation
demo_1_keyvalue_isolation()
```

## Expected Output

### Demo 1: KeyValue Isolation
```
╔════════════════════════════════════════╗
║ DEMO 1: KeyValue Namespace Isolation  ║
╚════════════════════════════════════════╝

ℹ Creating clients for three separate namespaces...
  • tenant-alice: Alice Corp's cache
  • tenant-bob: Bob Industries' cache
  • shared-services: Shared configuration

▶ Step 1: Store data in Alice's namespace
  Alice's account: {
    "company": "Alice Corp",
    "plan": "enterprise",
    "users": 500,
    "api_quota": 100000
  }
✓ Data stored in tenant-alice namespace

▶ Step 5: Verify key isolation
✓ Bob's namespace CANNOT see Alice's 'cache:user:alice'
✓ Alice's namespace CANNOT see Bob's 'cache:user:bob'
```

## Integration Status

**Current State**: Demo script complete, client SDK in progress

- ✅ Demo script structure
- ✅ Multi-namespace examples
- ✅ Colored output and formatting
- 🔧 Python client SDK (gRPC stubs)
- 🔧 Proxy integration
- 🔧 End-to-end testing

**When Available**: This demo will run against a live Prism proxy once:
1. Proxy-launcher integration is complete (POC 5)
2. Python client gRPC implementation is finished
3. Authentication/authorization is integrated

## Use Cases

### Multi-Tenancy (SaaS)
- **Namespace per tenant**: `tenant-{company-id}`
- Perfect isolation, no data leakage
- Add tenants without code changes

### Team Segregation
- **Namespace per team**: `team-engineering`, `team-sales`
- Department-specific data streams
- Cross-functional visibility controls

### Environment Separation
- **Namespace per environment**: `prod`, `staging`, `dev`
- Identical code, different namespaces
- Clear separation of concerns

## Key Architectural Points

### Namespace Isolation Guarantees
1. **Data Isolation**: Keys in namespace A never visible in namespace B
2. **Pattern Isolation**: Operations in one namespace don't affect others
3. **Resource Isolation**: Per-namespace quotas and rate limits (when implemented)
4. **Security Isolation**: Per-namespace authentication and authorization

### Scalability Characteristics
- **Linear scaling**: Adding namespaces doesn't impact existing ones
- **Resource efficiency**: Single proxy handles all namespaces
- **Operational simplicity**: One deployment, many tenants

## Troubleshooting

### Import Errors
```bash
# Use uv run to ensure correct Python environment
uv run python docs-demo/demo1/multi_namespace_demo.py
```

### Connection Refused
```bash
# Ensure Prism proxy is running
# For now, this is expected as proxy integration is in progress
echo "Proxy integration coming in POC 5"
```

### Test Infrastructure Not Running
```bash
# Start backends
task test:infra-up

# Verify containers
podman ps
```

## Demo Narrative

**Setup** (15 seconds)
> "Let me show you Prism's namespace isolation - the foundation for secure multi-tenancy."

**Demo 1** (30 seconds)
> "Here we have three namespaces: Alice Corp, Bob Industries, and shared services.
> Watch what happens when we store the same key name in different namespaces..."
>
> "Alice and Bob both have 'config:account', but see completely different data.
> Bob cannot see Alice's keys, and Alice cannot see Bob's. Perfect isolation."

**Demo 2** (30 seconds)
> "Now let's look at messaging. Engineering publishes deployments, Marketing publishes campaigns,
> Sales publishes deals - all to their own namespaces. Zero cross-team pollution."

**Demo 3** (20 seconds)
> "You can use multiple patterns in the same namespace. Here's KeyValue for caching
> and Producer for events - both in 'customer-analytics' namespace."

**Demo 4** (45 seconds)
> "Finally, high-density multi-tenant performance. We're writing 10,000 keys per tenant across 10 tenants - that's 100,000 total writes.
> Watch the progress... all keys include the tenant identifier for validation.
>
> Now for readbacks: we publish requests to a pub/sub queue, then spawn 10 threads - one per tenant - to read back their keys in parallel.
> Each thread validates key/namespace correspondence. See the per-tenant statistics?
> 100,000 writes, 100,000 threaded reads, perfect isolation. Linear scalability."

**Conclusion** (15 seconds)
> "Single Prism proxy. Multiple isolated namespaces. Zero code changes.
> That's how Prism eliminates vendor lock-in while providing enterprise multi-tenancy."

## Next Steps

1. Wait for proxy-launcher integration (POC 5)
2. Complete Python client gRPC implementation
3. Add authentication/authorization
4. Test against live Prism proxy
5. Add performance metrics

## Related Demos

- **Demo 2**: Producer/Consumer patterns (load testing)
- **Demo 3**: Pattern launcher orchestration
- **Demo 4**: Comprehensive testing framework

## Files

- `multi_namespace_demo_rich.py` - Rich TUI version with full-screen interface and animations (recommended)
- `multi_namespace_demo.py` - Classic terminal version with colored output
- `README.md` - This file
