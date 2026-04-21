# Prism Executive-Level Demo Guide

**Created**: 2025-11-06
**Duration**: ~20 minutes (10 min demo + 10 min discussion)
**Audience**: Executive-level technical stakeholders

## Overview

This demo showcases the Prism Data Access Gateway's architectural soundness, modular design, and clear path to production. Rather than showing incomplete end-to-end integration, it demonstrates **vertical slice excellence** - each component working at production quality.

## What You'll Demonstrate

1. **Multi-Backend Flexibility**: KeyValue pattern running against 3 backends (MemStore, Redis, PostgreSQL) without code changes
2. **Production Performance**: Load test results showing 100+ req/sec sustained throughput
3. **Robust Orchestration**: Pattern launcher with full lifecycle management
4. **Comprehensive Testing**: 64+ acceptance tests validating multi-backend compatibility
5. **Documentation Excellence**: 157 design documents proving architectural maturity

## Prerequisites

**Required Software**:
- Go 1.23+
- Task (https://taskfile.dev)
- Docker Desktop OR Podman
- Git

**Time to Setup**: 5 minutes

**Hardware**: Any modern dev machine (Mac/Linux/Windows)

## Quick Start

```bash
# Clone and navigate to repo (if not already there)
cd /Users/jrepp/dev/data-access

# Run the demo script
./DEMO-SCRIPT.sh

# Or run individual demos
./DEMO-SCRIPT.sh --demo 1  # Multi-backend only
./DEMO-SCRIPT.sh --demo 2  # Load test only
```

## Demo Structure

### Part 1: The Narrative (3 minutes)

Use `DEMO-NARRATIVE.md` to tell the story:

1. **Business Problem** (30 seconds)
   - Multi-cloud complexity
   - Vendor lock-in costs ($200K+ per migration)
   - Security fragmentation
   - Operational sprawl

2. **Prism Solution** (1 minute)
   - Single API, multiple backends
   - Pattern-based abstractions
   - Unified security and observability
   - Cost savings through flexibility

3. **Current Status** (1.5 minutes)
   - 70K+ lines of production Go code
   - 4 patterns, 7 backends implemented
   - 80-86% test coverage
   - Clear 3-5 month roadmap to production

### Part 2: Live Demos (10 minutes)

The `DEMO-SCRIPT.sh` will walk through:

**Demo 1: Multi-Backend KeyValue** (3 minutes)
- Shows same test running against MemStore and Redis
- Highlights: Zero code changes, just configuration
- Key metric: <1ms MemStore, ~0.7ms Redis

**Demo 2: Load Test Results** (2 minutes)
- Multicast Registry pattern at scale
- Highlights: 101 req/sec sustained, composite backends (Redis + NATS)
- Key metric: 100% success rate over 60 seconds

**Demo 3: Launcher Orchestration** (2 minutes)
- Dynamic pattern spawning and lifecycle management
- Highlights: Health monitoring, graceful shutdown
- Shows: Production-ready process orchestration

**Demo 4: Testing Framework** (3 minutes)
- 64 acceptance tests across 2 backends
- Highlights: Automatic multi-backend validation
- Key metric: All tests pass in ~19 seconds

### Part 3: Q&A (10 minutes)

Common questions addressed in `DEMO-NARRATIVE.md`:
- Why not just use existing SDKs?
- Performance overhead concerns
- Backend-specific features handling
- Total cost of ownership
- Timeline to production

## Demo Execution Tips

### Before the Demo

1. **Test Run**: Execute `./DEMO-SCRIPT.sh` once to verify everything works
2. **Backend Startup**: Pre-start Docker containers with `task test:infra-up` to save time
3. **Terminal Setup**: Use large font (16-18pt) for visibility
4. **Network**: Ensure stable internet for Docker image pulls

### During the Demo

1. **Pause for Impact**: Use `demo_pause` between sections for questions
2. **Highlight Output**: Point out key metrics in real-time
3. **Show Code**: Open relevant files in editor (e.g., `pattern_service_test.go`)
4. **Architecture Diagram**: Have the flow diagram ready to display

### Handling Questions

**Q: Is this production-ready?**
- A: Core components are (patterns, launcher, testing). Integration layer needs 3-5 months.

**Q: What's the performance overhead?**
- A: Minimal. Patterns are in-process. Proxy adds <1ms for JWT validation.

**Q: How does this compare to [competitor]?**
- A: See "Technical Differentiators" section in DEMO-NARRATIVE.md

**Q: What if we need [specific backend]?**
- A: Show MEMO-004 backend implementability ranking. Most backends score 80-95/100.

## Demo Variants

### Fast Track (5 minutes)
- Demo 1: Multi-backend (2 min)
- Demo 2: Load test results (1 min)
- Summary (2 min)

### Deep Dive (30 minutes)
- Add architecture walkthrough
- Show actual code (pattern implementations)
- Live debugging of acceptance tests
- Performance profiling demonstration

### Executive Summary (2 minutes)
- Show load test results only
- Show test count (64 tests, 19s runtime)
- Show codebase stats (70K+ lines)
- Timeline slide (3-5 months to production)

## Success Metrics

After the demo, stakeholders should understand:

1. ✅ **Technical Maturity**: 70K+ lines, 80% coverage, production patterns
2. ✅ **Architectural Soundness**: Multi-backend flexibility proven
3. ✅ **Clear Roadmap**: 3-5 months with defined milestones
4. ✅ **Risk Mitigation**: 157 design docs, comprehensive testing
5. ✅ **Business Value**: Eliminates vendor lock-in, reduces migration costs 80%

## Troubleshooting

### Docker Connection Errors
```bash
# For Podman on macOS
export TESTCONTAINERS_RYUK_DISABLED=true
export DOCKER_HOST="unix://$(podman machine inspect --format '{{.ConnectionInfo.PodmanSocket.Path}}')"
```

### Tests Fail
```bash
# Restart backend infrastructure
task test:infra-down
task test:infra-up

# Verify backends are healthy
docker ps
```

### Script Hangs
```bash
# Set aggressive timeouts
export DEMO_PAUSE=1  # Reduce pause duration
export SKIP_SETUP=true  # Skip Docker setup if already running
```

## Post-Demo Follow-Up

### Share with Stakeholders

1. **Narrative Document**: Email `DEMO-NARRATIVE.md` (comprehensive context)
2. **RFC-018**: Share POC implementation strategy (proof of methodical execution)
3. **Load Test Results**: `cmd/prism-loadtest/load-test-results.txt` (hard numbers)
4. **Architecture Diagrams**: Export from docs-cms for presentations

### Next Steps Discussion

**Immediate Actions** (if approved):
1. Schedule kickoff meeting with engineering team
2. Set up weekly stakeholder sync (30 min)
3. Define success criteria for production launch
4. Allocate budget for infrastructure (Signoz, monitoring)

**Decisions Needed**:
1. Engineering allocation (2 senior engineers for 4-5 months?)
2. Timeline approval (3-5 months to production?)
3. Pilot program scope (internal dogfooding vs. external beta?)
4. Backend priorities (which backends first after MVP?)

## Files Reference

- `DEMO-NARRATIVE.md` - Complete presentation script and talking points
- `DEMO-SCRIPT.sh` - Automated demo execution script
- `docs-cms/rfcs/RFC-018-poc-implementation-strategy.md` - POC roadmap
- `tests/acceptance/patterns/keyvalue/pattern_service_test.go` - Acceptance tests
- `pkg/launcher/examples/basic_launch.go` - Launcher example
- `cmd/prism-loadtest/load-test-results.txt` - Load test results

## Contact

For questions about the demo:
- Technical deep dive: See RFC documents in `docs-cms/`
- Architecture questions: Refer to ADR documents
- Implementation status: Check `CHANGELOG.md` in `docusaurus/docs/`

## License

Internal demo materials. Do not distribute outside organization without approval.
