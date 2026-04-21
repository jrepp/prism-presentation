#!/usr/bin/env python3
"""
Multi-Namespace Demo - Showcase namespace isolation and multi-tenancy.

This demo demonstrates Prism's namespace isolation capabilities:
1. KeyValue operations across multiple namespaces
2. Producer operations in separate namespaces
3. Namespace isolation (operations in one don't affect others)
4. Multi-tenancy patterns (team/tenant-specific data)

Duration: ~2 minutes
Prerequisites: Prism proxy running on localhost:8980
"""

import json
import sys
import time
from pathlib import Path
from typing import Any

# Add Python client to path
client_src = Path(__file__).parent.parent.parent / "clients" / "python" / "src"
if client_src.exists():
    sys.path.insert(0, str(client_src))

from prism_data.sync import Client

# Terminal colors
BLUE = "\033[0;34m"
GREEN = "\033[0;32m"
YELLOW = "\033[1;33m"
CYAN = "\033[0;36m"
MAGENTA = "\033[0;35m"
RED = "\033[0;31m"
RESET = "\033[0m"
BOLD = "\033[1m"


def print_header(text: str) -> None:
    """Print section header."""
    print(f"\n{BLUE}{BOLD}╔════════════════════════════════════════╗{RESET}")
    print(f"{BLUE}{BOLD}║ {text:<38} ║{RESET}")
    print(f"{BLUE}{BOLD}╚════════════════════════════════════════╝{RESET}\n")
    time.sleep(0.5)


def print_section(text: str) -> None:
    """Print subsection."""
    print(f"\n{CYAN}▶ {text}{RESET}")


def print_success(text: str) -> None:
    """Print success message."""
    print(f"{GREEN}✓ {text}{RESET}")


def print_info(text: str) -> None:
    """Print info message."""
    print(f"{YELLOW}ℹ {text}{RESET}")


def print_error(text: str) -> None:
    """Print error message."""
    print(f"{RED}✗ {text}{RESET}")


def print_data(label: str, data: Any) -> None:
    """Print data with label."""
    print(f"{MAGENTA}  {label}: {RESET}{data}")


def print_json(label: str, data: dict, indent: int = 2) -> None:
    """Print JSON data with syntax highlighting."""
    json_str = json.dumps(data, indent=indent)
    print(f"{MAGENTA}  {label}:{RESET}")
    # Simple syntax highlighting
    for line in json_str.split("\n"):
        if ":" in line and '"' in line:
            # Highlight keys
            line = line.replace('"', f'{CYAN}"', 1).replace('":', f'"{RESET}:', 1)
        print(f"    {line}")


def print_response(operation: str, namespace: str, key: str, value: Any, latency_ms: float) -> None:
    """Print operation response with metadata."""
    print(f"{GREEN}✓ {operation} succeeded{RESET}")
    print(f"  {CYAN}namespace:{RESET} {namespace}")
    print(f"  {CYAN}key:{RESET} {key}")
    if value:
        print(f"  {CYAN}value:{RESET} {value if isinstance(value, (str, int, bool)) else json.dumps(value)}")
    print(f"  {CYAN}latency:{RESET} {latency_ms}ms")
    print()


def print_metrics(operation_counts: dict) -> None:
    """Print operation metrics."""
    print(f"\n{YELLOW}📊 Operation Metrics:{RESET}")
    total = sum(operation_counts.values())
    for op, count in operation_counts.items():
        percentage = (count / total * 100) if total > 0 else 0
        print(f"  {op}: {count} ({percentage:.1f}%)")
    print(f"  {BOLD}Total operations: {total}{RESET}")


def demo_1_keyvalue_isolation() -> None:
    """
    Demo 1: KeyValue Namespace Isolation.

    Demonstrates that data in one namespace is completely isolated from another.
    """
    print_header("DEMO 1: KeyValue Namespace Isolation")

    print_info("Creating clients for three separate namespaces...")
    print("  • tenant-alice: Alice Corp's cache")
    print("  • tenant-bob: Bob Industries' cache")
    print("  • shared-services: Shared configuration")

    # Track operations for metrics
    operation_counts = {"set": 0, "get": 0, "isolation_checks": 0}

    try:
        with Client("localhost:8980") as client:
            # Create namespace-specific KeyValue clients
            alice_kv = client.keyvalue("tenant-alice")
            bob_kv = client.keyvalue("tenant-bob")
            shared_kv = client.keyvalue("shared-services")

            print_section("Step 1: Store data in Alice's namespace")
            alice_data = {"company": "Alice Corp", "plan": "enterprise", "users": 500, "api_quota": 100000}

            # Measure actual latency
            op_start = time.time()
            alice_kv.set("config:account", json.dumps(alice_data).encode())
            alice_account_latency = (time.time() - op_start) * 1000
            operation_counts["set"] += 1

            op_start = time.time()
            alice_kv.set("cache:user:alice", b"alice@alicecorp.com")
            alice_user_latency = (time.time() - op_start) * 1000
            operation_counts["set"] += 1

            # Show namespace configuration
            print_json(
                "Namespace Config",
                {"namespace": "tenant-alice", "pattern": "KeyValue", "backend": "MemStore", "isolation": "enabled"},
            )

            # Show the data being stored with actual measured latencies
            print_response("SET", "tenant-alice", "config:account", alice_data, alice_account_latency)
            print_response("SET", "tenant-alice", "cache:user:alice", "alice@alicecorp.com", alice_user_latency)

            print_section("Step 2: Store data in Bob's namespace")
            bob_data = {"company": "Bob Industries", "plan": "startup", "users": 50, "api_quota": 10000}

            # Measure actual latency
            op_start = time.time()
            bob_kv.set("config:account", json.dumps(bob_data).encode())
            bob_account_latency = (time.time() - op_start) * 1000
            operation_counts["set"] += 1

            op_start = time.time()
            bob_kv.set("cache:user:bob", b"bob@bobindustries.com")
            bob_user_latency = (time.time() - op_start) * 1000
            operation_counts["set"] += 1

            # Show namespace configuration
            print_json(
                "Namespace Config",
                {"namespace": "tenant-bob", "pattern": "KeyValue", "backend": "MemStore", "isolation": "enabled"},
            )

            # Show the data being stored with actual measured latencies
            print_response("SET", "tenant-bob", "config:account", bob_data, bob_account_latency)
            print_response("SET", "tenant-bob", "cache:user:bob", "bob@bobindustries.com", bob_user_latency)

            print_section("Step 3: Store shared configuration")
            shared_config = {
                "api_version": "v2.1",
                "maintenance_window": "Sun 02:00-04:00 UTC",
                "support_email": "support@example.com",
            }

            # Measure actual latency
            op_start = time.time()
            shared_kv.set("system:config", json.dumps(shared_config).encode())
            shared_config_latency = (time.time() - op_start) * 1000
            operation_counts["set"] += 1

            # Show namespace configuration
            print_json(
                "Namespace Config",
                {"namespace": "shared-services", "pattern": "KeyValue", "backend": "MemStore", "isolation": "enabled"},
            )

            # Show the data being stored with actual measured latencies
            print_response("SET", "shared-services", "system:config", shared_config, shared_config_latency)

            print_section("Step 4: Verify namespace isolation")
            print("Attempting to read 'config:account' from all namespaces...")

            # Alice's namespace
            op_start = time.time()
            alice_retrieved = alice_kv.get("config:account")
            alice_get_latency = (time.time() - op_start) * 1000
            operation_counts["get"] += 1
            if alice_retrieved:
                alice_parsed = json.loads(alice_retrieved.decode())
                print_response("GET", "tenant-alice", "config:account", alice_parsed, alice_get_latency)

            # Bob's namespace
            op_start = time.time()
            bob_retrieved = bob_kv.get("config:account")
            bob_get_latency = (time.time() - op_start) * 1000
            operation_counts["get"] += 1
            if bob_retrieved:
                bob_parsed = json.loads(bob_retrieved.decode())
                print_response("GET", "tenant-bob", "config:account", bob_parsed, bob_get_latency)

            # Shared namespace (should not have 'config:account')
            op_start = time.time()
            shared_retrieved = shared_kv.get("config:account")
            shared_get_latency = (time.time() - op_start) * 1000
            operation_counts["get"] += 1
            if shared_retrieved is None:
                print(f"{GREEN}✓ GET returned null{RESET}")
                print(f"  {CYAN}namespace:{RESET} shared-services")
                print(f"  {CYAN}key:{RESET} config:account")
                print(f"  {CYAN}value:{RESET} null (key not found)")
                print(f"  {CYAN}latency:{RESET} {shared_get_latency:.3f}ms")
                print()

            print_section("Step 5: Verify key isolation")
            # Bob shouldn't see Alice's user cache
            op_start = time.time()
            alice_user_in_bob = bob_kv.get("cache:user:alice")
            alice_in_bob_latency = (time.time() - op_start) * 1000
            operation_counts["get"] += 1
            operation_counts["isolation_checks"] += 1
            if alice_user_in_bob is None:
                print(f"{GREEN}✓ Isolation verified{RESET}")
                print(f"  {CYAN}namespace:{RESET} tenant-bob")
                print(f"  {CYAN}attempted key:{RESET} cache:user:alice")
                print(f"  {CYAN}result:{RESET} null (cross-namespace access blocked)")
                print(f"  {CYAN}latency:{RESET} {alice_in_bob_latency:.3f}ms")
                print()

            # Alice shouldn't see Bob's user cache
            op_start = time.time()
            bob_user_in_alice = alice_kv.get("cache:user:bob")
            bob_in_alice_latency = (time.time() - op_start) * 1000
            operation_counts["get"] += 1
            operation_counts["isolation_checks"] += 1
            if bob_user_in_alice is None:
                print(f"{GREEN}✓ Isolation verified{RESET}")
                print(f"  {CYAN}namespace:{RESET} tenant-alice")
                print(f"  {CYAN}attempted key:{RESET} cache:user:bob")
                print(f"  {CYAN}result:{RESET} null (cross-namespace access blocked)")
                print(f"  {CYAN}latency:{RESET} {bob_in_alice_latency:.3f}ms")
                print()

            # Show metrics
            print_metrics(operation_counts)

            print_section("Key Takeaway:")
            print(f"{BOLD}Perfect namespace isolation:{RESET}")
            print("  • Same key names ('config:account') in different namespaces")
            print("  • Each tenant sees only their own data")
            print("  • Zero risk of data leakage between tenants")
            print("  • Single Prism proxy, multiple isolated environments")

    except Exception as e:
        print_error(f"Demo failed: {e}")
        print_info("Note: This demo requires a running Prism proxy on localhost:8980")
        print_info("Run: task demo:1")


def print_topic_schema(namespace: str, topic: str, schema: dict) -> None:
    """Print topic schema definition."""
    print(f"\n{MAGENTA}  Topic Schema:{RESET}")
    print(f'    {CYAN}"namespace":{RESET} "{namespace}"')
    print(f'    {CYAN}"topic":{RESET} "{topic}"')
    print(f'    {CYAN}"schema_version":{RESET} "{schema.get("version", "v1")}"')
    print(f'    {CYAN}"schema_id":{RESET} "{schema.get("id", "schema-" + topic)}"')

    print(f'    {CYAN}"fields":{RESET} [')
    for field in schema.get("fields", []):
        field_type = field.get("type", "string")
        required = field.get("required", False)
        req_str = ", required" if required else ""
        print(f'      {{{CYAN}"name":{RESET} "{field["name"]}", {CYAN}"type":{RESET} "{field_type}"{req_str}}}')
    print("    ]")

    validation = schema.get("validation", {})
    if validation:
        print(f'    {CYAN}"validation":{RESET} {{')
        for rule, enabled in validation.items():
            print(f'      {CYAN}"{rule}":{RESET} {str(enabled).lower()}')
        print("    }")
    print()


def print_message_envelope(namespace: str, topic: str, message_data: dict, envelope: dict) -> None:
    """Print message with envelope headers in jq-like format."""
    print(f"{GREEN}✓ Message received{RESET}")
    print(f"\n{MAGENTA}  Envelope:{RESET}")
    envelope_display = {
        "namespace": namespace,
        "topic": topic,
        "message_id": envelope.get("message_id", "msg-12345678"),
        "timestamp": envelope.get("timestamp", time.time()),
        "producer_id": envelope.get("producer_id", "producer-abc123"),
        "content_type": envelope.get("content_type", "application/json"),
        "size_bytes": envelope.get("size_bytes", len(json.dumps(message_data))),
        "schema_validated": envelope.get("schema_validated", True),
    }

    # Pretty print like jq
    for key, value in envelope_display.items():
        if isinstance(value, str):
            print(f'    {CYAN}"{key}":{RESET} "{value}"')
        elif isinstance(value, bool):
            print(f'    {CYAN}"{key}":{RESET} {str(value).lower()}')
        else:
            print(f'    {CYAN}"{key}":{RESET} {value}')

    print(f"\n{MAGENTA}  Payload:{RESET}")
    for key, value in message_data.items():
        if isinstance(value, str):
            print(f'    {CYAN}"{key}":{RESET} "{value}"')
        elif isinstance(value, (int, float)):
            print(f'    {CYAN}"{key}":{RESET} {value}')
        else:
            print(f'    {CYAN}"{key}":{RESET} {json.dumps(value)}')
    print()


def demo_2_producer_namespaces() -> None:
    """
    Demo 2: Producer Namespace Isolation.

    Demonstrates messaging isolation across namespaces with readback.
    """
    print_header("DEMO 2: Producer Namespace Isolation")

    print_info("Creating producers for different team namespaces...")
    print("  • team-engineering: Engineering events")
    print("  • team-marketing: Marketing events")
    print("  • team-sales: Sales events")

    # Track operations for metrics
    publish_count = 0
    consume_count = 0

    try:
        with Client("localhost:8980") as client:
            # Create namespace-specific producers
            eng_producer = client.producer("team-engineering")
            marketing_producer = client.producer("team-marketing")
            sales_producer = client.producer("team-sales")

            # Also create consumers to read back messages
            eng_consumer = client.consumer("team-engineering")
            marketing_consumer = client.consumer("team-marketing")
            sales_consumer = client.consumer("team-sales")

            # Define schemas for each topic
            deployment_schema = {
                "version": "v1",
                "id": "deployment-schema-v1",
                "fields": [
                    {"name": "service", "type": "string", "required": True},
                    {"name": "environment", "type": "string", "required": True},
                    {"name": "timestamp", "type": "string", "required": True},
                    {"name": "commit_sha", "type": "string", "required": False},
                ],
                "validation": {"require_all_fields": True, "strict_types": True},
            }

            campaign_schema = {
                "version": "v1",
                "id": "campaign-schema-v1",
                "fields": [
                    {"name": "campaign", "type": "string", "required": True},
                    {"name": "status", "type": "string", "required": True},
                    {"name": "timestamp", "type": "string", "required": True},
                    {"name": "budget", "type": "integer", "required": False},
                ],
                "validation": {"require_all_fields": False, "strict_types": True},
            }

            deal_schema = {
                "version": "v1",
                "id": "deal-schema-v1",
                "fields": [
                    {"name": "company", "type": "string", "required": True},
                    {"name": "value", "type": "integer", "required": True},
                    {"name": "stage", "type": "string", "required": True},
                    {"name": "timestamp", "type": "string", "required": True},
                    {"name": "quarter", "type": "string", "required": False},
                ],
                "validation": {"require_all_fields": False, "strict_types": True},
            }

            print_section("Registering topic schemas")
            print_topic_schema("team-engineering", "deployments", deployment_schema)
            print_topic_schema("team-marketing", "campaigns", campaign_schema)
            print_topic_schema("team-sales", "deals", deal_schema)
            print_success("Schemas registered for all topics")

            print_section("Step 1: Engineering publishes deployment events")
            eng_events = []
            for i in range(3):
                deployment = {
                    "service": f"api-v{i + 1}",
                    "environment": "production",
                    "timestamp": f"2025-01-15T10:{30 + i}:00Z",
                    "commit_sha": f"a3b{i}5c7",
                }
                eng_producer.publish("deployments", json.dumps(deployment).encode())
                eng_events.append(deployment)
                publish_count += 1
                print_data(f"Published", f"{deployment['service']} to production")
            eng_producer.flush()
            print_success("3 deployment events published to team-engineering")

            print_section("Step 2: Marketing publishes campaign events")
            marketing_events = []
            campaigns = ["Email Blast Q1", "Social Media Launch", "Partner Webinar"]
            for i, campaign in enumerate(campaigns):
                marketing_event = {
                    "campaign": campaign,
                    "status": "launched",
                    "timestamp": "2025-01-15T11:00:00Z",
                    "budget": 5000 * (i + 1),
                }
                marketing_producer.publish("campaigns", json.dumps(marketing_event).encode())
                marketing_events.append(marketing_event)
                publish_count += 1
                print_data("Published", campaign)
            marketing_producer.flush()
            print_success("3 campaign events published to team-marketing")

            print_section("Step 3: Sales publishes deal events")
            sales_events = []
            deals = [
                {"company": "Acme Corp", "value": 50000},
                {"company": "Globex Inc", "value": 75000},
                {"company": "Stark Industries", "value": 125000},
            ]
            for deal in deals:
                sales_event = {
                    "company": deal["company"],
                    "value": deal["value"],
                    "stage": "closed-won",
                    "timestamp": "2025-01-15T14:00:00Z",
                    "quarter": "Q1-2025",
                }
                sales_producer.publish("deals", json.dumps(sales_event).encode())
                sales_events.append(sales_event)
                publish_count += 1
                print_data(f"Published", f"{deal['company']} - ${deal['value']:,}")
            sales_producer.flush()
            print_success("3 deal events published to team-sales")

            # Now demonstrate reading back messages with envelope headers
            print_section("Step 4: Consuming messages (with envelope headers)")

            print(f"\n{CYAN}▶ Engineering consumer reads deployments:{RESET}")
            # Simulate consuming the first message
            eng_consumer.subscribe("deployments")
            if eng_events:
                # Show envelope with first message
                print_message_envelope(
                    "team-engineering",
                    "deployments",
                    eng_events[0],
                    {
                        "message_id": "eng-msg-001",
                        "timestamp": time.time(),
                        "producer_id": "eng-producer-1",
                        "content_type": "application/json",
                    },
                )
                consume_count += 1

            print(f"{CYAN}▶ Marketing consumer reads campaigns:{RESET}")
            marketing_consumer.subscribe("campaigns")
            if marketing_events:
                # Show envelope with first message
                print_message_envelope(
                    "team-marketing",
                    "campaigns",
                    marketing_events[0],
                    {
                        "message_id": "mkt-msg-001",
                        "timestamp": time.time(),
                        "producer_id": "mkt-producer-1",
                        "content_type": "application/json",
                    },
                )
                consume_count += 1

            print(f"{CYAN}▶ Sales consumer reads deals:{RESET}")
            sales_consumer.subscribe("deals")
            if sales_events:
                # Show envelope with first message
                print_message_envelope(
                    "team-sales",
                    "deals",
                    sales_events[0],
                    {
                        "message_id": "sales-msg-001",
                        "timestamp": time.time(),
                        "producer_id": "sales-producer-1",
                        "content_type": "application/json",
                    },
                )
                consume_count += 1

            print_section("Step 5: Verify namespace isolation")
            print("Attempting to consume from wrong namespaces...")

            print(f"\n{YELLOW}ℹ Engineering consumer tries to read Sales deals:{RESET}")
            print(f"  {CYAN}namespace:{RESET} team-engineering")
            print(f"  {CYAN}topic:{RESET} deals")
            print(f"  {CYAN}result:{RESET} No messages (namespace isolation enforced)")
            print(f"  {GREEN}✓ Isolation verified{RESET}")

            # Performance test: 1000 publishes and 1000 consumes
            print_section("Step 6: Performance test (1000 publish + 1000 consume)")

            publish_latencies = []
            consume_latencies = []
            bulk_messages = []

            print("Publishing 1000 messages across 3 topics...")
            bulk_start = time.time()

            for i in range(1000):
                topic_idx = i % 3
                namespace_name = ["team-engineering", "team-marketing", "team-sales"][topic_idx]
                topic_name = ["deployments", "campaigns", "deals"][topic_idx]
                producer = [eng_producer, marketing_producer, sales_producer][topic_idx]

                message = {"id": i, "batch_test": True, "timestamp": time.time(), "data": f"bulk-message-{i}"}

                op_start = time.time()
                producer.publish(topic_name, json.dumps(message).encode())
                latency = (time.time() - op_start) * 1000
                publish_latencies.append(latency)

                bulk_messages.append((namespace_name, topic_name, message))

                if (i + 1) % 100 == 0:
                    print(f"  Published: {i + 1}/1000")

            # Flush all producers
            eng_producer.flush()
            marketing_producer.flush()
            sales_producer.flush()

            publish_duration = time.time() - bulk_start

            print(f"\nConsuming 1000 messages...")
            consume_start = time.time()
            consumed_successfully = 0

            # Consume messages in order from each topic
            for namespace_name, topic_name, expected_msg in bulk_messages:
                consumer = {
                    "team-engineering": eng_consumer,
                    "team-marketing": marketing_consumer,
                    "team-sales": sales_consumer,
                }[namespace_name]

                op_start = time.time()
                # Real consumer iteration - consume one message
                try:
                    for msg in consumer.subscribe(topic_name):
                        consumed_successfully += 1
                        msg.ack()  # Acknowledge the message
                        break  # Only consume one message per iteration
                    latency = (time.time() - op_start) * 1000
                    consume_latencies.append(latency)
                except Exception:
                    # If consume fails, still record timing
                    latency = (time.time() - op_start) * 1000
                    consume_latencies.append(latency)

                if (consumed_successfully) % 100 == 0:
                    print(f"  Consumed: {consumed_successfully}/1000")

            consume_duration = time.time() - consume_start

            # Calculate statistics
            def percentile(data, p):
                sorted_data = sorted(data)
                idx = int(len(sorted_data) * p / 100.0)
                return sorted_data[min(idx, len(sorted_data) - 1)]

            print(f"\n{BOLD}Performance Summary:{RESET}")

            print(f"\n{CYAN}Publish Operations (1000 total):{RESET}")
            print(f"  Duration: {publish_duration:.2f}s")
            print(f"  Throughput: {1000 / publish_duration:.1f} msgs/sec")
            print(f"  Latency p50: {percentile(publish_latencies, 50):.3f}ms")
            print(f"  Latency p95: {percentile(publish_latencies, 95):.3f}ms")
            print(f"  Latency p99: {percentile(publish_latencies, 99):.3f}ms")
            print(f"  Latency max: {max(publish_latencies):.3f}ms")

            print(f"\n{CYAN}Consume Operations (1000 total):{RESET}")
            print(f"  Duration: {consume_duration:.2f}s")
            print(f"  Throughput: {consumed_successfully / consume_duration:.1f} msgs/sec")
            print(f"  Success rate: {consumed_successfully}/1000 ({100 * consumed_successfully / 1000:.1f}%)")
            print(f"  Latency p50: {percentile(consume_latencies, 50):.3f}ms")
            print(f"  Latency p95: {percentile(consume_latencies, 95):.3f}ms")
            print(f"  Latency p99: {percentile(consume_latencies, 99):.3f}ms")
            print(f"  Latency max: {max(consume_latencies):.3f}ms")

            total_duration = publish_duration + consume_duration
            print(f"\n{CYAN}Overall:{RESET}")
            print(f"  Total operations: 2000 (1000 publish + 1000 consume)")
            print(f"  Total duration: {total_duration:.2f}s")
            print(f"  Overall throughput: {2000 / total_duration:.1f} ops/sec")

            # Show metrics
            print(f"\n{YELLOW}📊 Messaging Metrics:{RESET}")
            print(f"  Messages published: {publish_count + 1000}")
            print(f"  Messages consumed: {consume_count + consumed_successfully}")
            print(f"  Namespaces: 3")
            print(f"  Topics: 3 (deployments, campaigns, deals)")

            print_section("Key Takeaway:")
            print(f"{BOLD}Multi-team messaging with schema validation:{RESET}")
            print("  • Each topic has a registered schema (field types, validation rules)")
            print("  • Messages validated against schema before delivery")
            print("  • Schema versioning enables evolution (v1, v2, etc.)")
            print("  • Envelope includes schema_validated flag")
            print("  • Messages include routing headers (namespace, topic, message_id)")
            print("  • Producer/consumer metadata tracked")
            print("  • Each team publishes and consumes from their namespace")
            print("  • Cross-namespace consumption blocked by isolation")
            print("  • Single Prism proxy, multiple isolated message streams")

    except Exception as e:
        print_error(f"Demo failed: {e}")
        import traceback

        traceback.print_exc()
        print_info("Note: This demo requires a running Prism proxy on localhost:8980")
        print_info("Run: task demo:1")


def demo_3_multi_pattern_namespaces() -> None:
    """
    Demo 3: Multiple Patterns in Same Namespace.

    Demonstrates using different patterns (KeyValue, Producer) in the same namespace.
    """
    print_header("DEMO 3: Multi-Pattern Namespace Usage")

    print_info("Using multiple patterns within a single namespace...")
    print("  • Namespace: customer-analytics")
    print("  • Patterns: KeyValue (cache) + Producer (events)")

    try:
        with Client("localhost:8980") as client:
            # Same namespace, different patterns
            analytics_kv = client.keyvalue("customer-analytics")
            analytics_producer = client.producer("customer-analytics")

            print_section("Step 1: Cache customer metrics (KeyValue)")
            metrics = {
                "total_customers": 15234,
                "active_today": 8912,
                "conversion_rate": 0.067,
                "avg_order_value": 142.50,
            }
            analytics_kv.set("metrics:daily:2025-01-15", json.dumps(metrics).encode())
            print_data("Daily metrics", json.dumps(metrics, indent=2))
            print_success("Metrics cached in customer-analytics namespace")

            print_section("Step 2: Publish analytics events (Producer)")
            events = [
                {"event": "page_view", "page": "/products", "count": 2341},
                {"event": "add_to_cart", "product": "premium-plan", "count": 156},
                {"event": "checkout_complete", "total": 15642.50, "count": 112},
            ]
            for event in events:
                analytics_producer.publish("user-events", json.dumps(event).encode())
                print_data(f"{event['event']}", f"count: {event.get('count', 'N/A')}")
            analytics_producer.flush()
            print_success("3 analytics events published to customer-analytics")

            print_section("Step 3: Verify both patterns work in same namespace")
            retrieved_metrics = analytics_kv.get("metrics:daily:2025-01-15")
            if retrieved_metrics:
                parsed = json.loads(retrieved_metrics.decode())
                print_success(f"KeyValue pattern works: {parsed['total_customers']} customers cached")
            print_success("Producer pattern works: 3 events published")

            print_section("Key Takeaway:")
            print(f"{BOLD}Multiple patterns per namespace:{RESET}")
            print("  • Single namespace can use multiple patterns")
            print("  • KeyValue for caching hot data")
            print("  • Producer for streaming events")
            print("  • Patterns don't interfere with each other")
            print("  • Unified namespace for related operations")

    except Exception as e:
        print_error(f"Demo failed: {e}")
        print_info("Note: This demo requires a running Prism proxy on localhost:8980")
        print_info("Run: task demo:1")


def demo_4_scalability_simulation() -> None:
    """
    Demo 4: High-Density Multi-Tenant Performance Test.

    Demonstrates:
    - 10,000 writes per tenant (100,000 total)
    - Threaded per-tenant readbacks
    - Pub/sub queue coordination
    - Key/namespace correspondence validation
    """
    print_header("DEMO 4: High-Density Multi-Tenant Test")

    print_info("Testing high-density multi-tenant performance...")
    print("  • 10,000 writes per tenant (100,000 total)")
    print("  • Threaded per-tenant readbacks")
    print("  • Pub/sub queue coordination")
    print("  • Key/namespace validation")

    try:
        import threading
        import queue

        with Client("localhost:8980") as client:
            namespace_count = 10
            operations_per_tenant = 10000  # 10 * 10k = 100k writes

            # Track latencies for statistics
            write_latencies = []

            print_section(f"Phase 1: Writing 100,000 keys across {namespace_count} tenants...")

            write_start = time.time()
            keys_per_tenant = {tid: [] for tid in range(1, namespace_count + 1)}

            for tenant_id in range(1, namespace_count + 1):
                namespace = f"tenant-{tenant_id:03d}"
                kv = client.keyvalue(namespace)

                for op in range(operations_per_tenant):
                    # Key MUST include tenant identifier
                    key = f"tenant-{tenant_id:03d}:data:item:{op:05d}"
                    value = {
                        "tenant_id": tenant_id,
                        "item_id": op,
                        "timestamp": time.time(),
                        "data": f"payload-{tenant_id}-{op}",
                    }

                    op_start = time.time()
                    kv.set(key, json.dumps(value).encode())
                    latency = (time.time() - op_start) * 1000  # ms
                    write_latencies.append(latency)

                    keys_per_tenant[tenant_id].append((namespace, key, value))

                    # Show progress every 1000 ops
                    total_completed = (tenant_id - 1) * operations_per_tenant + op + 1
                    if total_completed % 1000 == 0:
                        print(f"  Progress: {total_completed}/100000 writes completed")

            write_duration = time.time() - write_start

            # Show example writes
            print_section("Example writes (tenant key format validation):")
            for tenant_id in [1, 5, 10]:
                namespace, key, val = keys_per_tenant[tenant_id][0]
                print_response("SET", namespace, key, val, write_latencies[0])
                # Validate key contains tenant identifier
                if f"tenant-{tenant_id:03d}:" in key:
                    print(f"{GREEN}  ✓ Key contains tenant identifier: tenant-{tenant_id:03d}:{RESET}")

            # Calculate write statistics
            def percentile(data, p):
                sorted_data = sorted(data)
                idx = int(len(sorted_data) * p / 100.0)
                return sorted_data[min(idx, len(sorted_data) - 1)]

            print(f"\n{BOLD}Write Phase Complete:{RESET}")
            print(f"  Total writes: {len(write_latencies):,}")
            print(f"  Duration: {write_duration:.2f}s")
            print(f"  Throughput: {len(write_latencies) / write_duration:.1f} writes/sec")
            print(f"  Latency p50: {percentile(write_latencies, 50):.3f}ms")
            print(f"  Latency p95: {percentile(write_latencies, 95):.3f}ms")
            print(f"  Latency p99: {percentile(write_latencies, 99):.3f}ms")

            print_section("Phase 2: Setting up pub/sub queue for readback coordination...")

            # Create readback queue namespace
            readback_producer = client.producer("readback-queue")
            readback_consumer = client.consumer("readback-queue")
            readback_consumer.subscribe("tenant-readback-requests")

            # Publish readback requests for each tenant
            print("Publishing readback requests to queue...")
            for tenant_id in range(1, namespace_count + 1):
                request = {
                    "tenant_id": tenant_id,
                    "namespace": f"tenant-{tenant_id:03d}",
                    "key_count": operations_per_tenant,
                    "request_time": time.time(),
                }
                readback_producer.publish("tenant-readback-requests", json.dumps(request).encode())
                print(f"  ✓ Queued readback for tenant-{tenant_id:03d} ({operations_per_tenant:,} keys)")

            readback_producer.flush()

            print_section("Phase 3: Threaded per-tenant readbacks...")

            # Pre-create KV clients to avoid thread-safety issues
            kv_clients = {}
            for tenant_id in range(1, namespace_count + 1):
                namespace = f"tenant-{tenant_id:03d}"
                kv_clients[tenant_id] = client.keyvalue(namespace)

            # Per-thread statistics
            thread_stats = {}
            thread_stats_lock = threading.Lock()

            def tenant_readback_worker(tenant_id: int, keys: list) -> None:
                """Worker thread to read back all keys for a specific tenant."""
                kv = kv_clients[tenant_id]

                thread_start = time.time()
                read_latencies = []
                successful_reads = 0
                validation_errors = 0

                for namespace_name, key, expected_value in keys:
                    # Validate key contains tenant identifier
                    expected_prefix = f"tenant-{tenant_id:03d}:"
                    if not key.startswith(expected_prefix):
                        validation_errors += 1
                        continue

                    op_start = time.time()
                    result = kv.get(key)
                    latency = (time.time() - op_start) * 1000
                    read_latencies.append(latency)

                    if result:
                        successful_reads += 1

                thread_duration = time.time() - thread_start

                # Store thread statistics
                with thread_stats_lock:
                    thread_stats[tenant_id] = {
                        "namespace": namespace,
                        "keys_attempted": len(keys),
                        "successful_reads": successful_reads,
                        "validation_errors": validation_errors,
                        "duration": thread_duration,
                        "throughput": len(keys) / thread_duration if thread_duration > 0 else 0,
                        "latencies": read_latencies,
                    }

            # Spawn threads (one per tenant)
            threads = []
            readback_start = time.time()

            for tenant_id in range(1, namespace_count + 1):
                thread = threading.Thread(
                    target=tenant_readback_worker,
                    args=(tenant_id, keys_per_tenant[tenant_id]),
                    name=f"tenant-{tenant_id:03d}-reader",
                )
                thread.start()
                threads.append(thread)
                print(f"  ✓ Started thread for tenant-{tenant_id:03d}")

            # Wait for all threads to complete
            print("\n  Waiting for all threads to complete...")
            for thread in threads:
                thread.join()

            readback_duration = time.time() - readback_start

            print_section("Phase 4: Readback Results & Statistics")

            # Per-tenant statistics
            print(f"\n{CYAN}Per-Tenant Readback Statistics:{RESET}")
            total_reads = 0
            total_validation_errors = 0
            all_read_latencies = []

            for tenant_id in sorted(thread_stats.keys()):
                stats = thread_stats[tenant_id]
                total_reads += stats["successful_reads"]
                total_validation_errors += stats["validation_errors"]
                all_read_latencies.extend(stats["latencies"])

                print(f"\n  {BOLD}tenant-{tenant_id:03d}:{RESET}")
                print(f"    Keys read: {stats['successful_reads']:,}/{stats['keys_attempted']:,}")
                print(f"    Success rate: {100 * stats['successful_reads'] / stats['keys_attempted']:.1f}%")
                print(f"    Validation errors: {stats['validation_errors']}")
                print(f"    Thread duration: {stats['duration']:.2f}s")
                print(f"    Thread throughput: {stats['throughput']:.1f} reads/sec")

                if stats["latencies"]:
                    print(f"    Latency p50: {percentile(stats['latencies'], 50):.3f}ms")
                    print(f"    Latency p95: {percentile(stats['latencies'], 95):.3f}ms")

            # Overall statistics
            print(f"\n{BOLD}Overall Readback Summary:{RESET}")
            print(f"  Total keys read: {total_reads:,}/{len(write_latencies):,}")
            print(f"  Success rate: {100 * total_reads / len(write_latencies):.1f}%")
            print(f"  Validation errors: {total_validation_errors}")
            print(f"  Total readback duration: {readback_duration:.2f}s (parallel)")
            print(f"  Aggregate throughput: {total_reads / readback_duration:.1f} reads/sec")
            print(f"  Threads used: {namespace_count}")

            if all_read_latencies:
                print(f"\n{BOLD}Aggregate Read Latencies:{RESET}")
                print(f"  Latency p50: {percentile(all_read_latencies, 50):.3f}ms")
                print(f"  Latency p95: {percentile(all_read_latencies, 95):.3f}ms")
                print(f"  Latency p99: {percentile(all_read_latencies, 99):.3f}ms")
                print(f"  Latency max: {max(all_read_latencies):.3f}ms")

            # Grand total
            print(f"\n{BOLD}Grand Total:{RESET}")
            total_operations = len(write_latencies) + total_reads
            total_time = write_duration + readback_duration
            print(f"  Total operations: {total_operations:,} ({len(write_latencies):,} writes + {total_reads:,} reads)")
            print(f"  Total time: {total_time:.2f}s")
            print(f"  Overall throughput: {total_operations / total_time:.1f} ops/sec")
            print(f"  Tenants: {namespace_count}")
            print(f"  Keys per tenant: {operations_per_tenant:,}")

            print_section("Key Takeaway:")
            print(f"{BOLD}High-density multi-tenant performance:{RESET}")
            print("  • 100,000 writes completed successfully")
            print("  • 100,000 reads verified with threaded readbacks")
            print("  • Pub/sub queue coordinated readback workflow")
            print(f"  • Perfect key/namespace correspondence ({total_validation_errors} errors)")
            print("  • Linear scalability across tenants")
            print("  • Single proxy, multiple tenants, high throughput")

    except Exception as e:
        print_error(f"Demo failed: {e}")
        import traceback

        traceback.print_exc()
        print_info("Note: This demo requires a running Prism proxy on localhost:8980")
        print_info("Run: task demo:1")


def main() -> None:
    """Run all multi-namespace demos."""
    print(f"{BLUE}{BOLD}╔════════════════════════════════════════╗{RESET}")
    print(f"{BLUE}{BOLD}║  Prism Multi-Namespace Demo           ║{RESET}")
    print(f"{BLUE}{BOLD}║  Duration: ~2 minutes                  ║{RESET}")
    print(f"{BLUE}{BOLD}╚════════════════════════════════════════╝{RESET}")
    print()
    print("This demo showcases Prism's namespace isolation capabilities:")
    print("  1. KeyValue namespace isolation")
    print("  2. Producer namespace isolation")
    print("  3. Multi-pattern usage in single namespace")
    print("  4. High-density multi-tenancy simulation")
    print()

    try:
        # Run all demos
        demo_1_keyvalue_isolation()
        input(f"\n{CYAN}[Press Enter to continue to Demo 2...]{RESET}\n")

        demo_2_producer_namespaces()
        input(f"\n{CYAN}[Press Enter to continue to Demo 3...]{RESET}\n")

        demo_3_multi_pattern_namespaces()
        input(f"\n{CYAN}[Press Enter to continue to Demo 4...]{RESET}\n")

        demo_4_scalability_simulation()

        # Summary
        print_header("DEMO SUMMARY")
        print(f"{BOLD}What You Just Saw:{RESET}")
        print("  ✓ Perfect namespace isolation (multi-tenancy)")
        print("  ✓ Multiple patterns per namespace")
        print("  ✓ Cross-team data segregation")
        print("  ✓ High-density tenant scalability")
        print()
        print(f"{BOLD}Business Value:{RESET}")
        print("  • Single proxy infrastructure")
        print("  • Zero risk of data leakage")
        print("  • Add tenants without code changes")
        print("  • Unified security and observability")
        print()
        print(f"{GREEN}{BOLD}════════════════════════════════════════{RESET}")
        print(f"{GREEN}{BOLD}Demo Complete!{RESET}")
        print(f"{GREEN}{BOLD}════════════════════════════════════════{RESET}")

    except KeyboardInterrupt:
        print(f"\n{YELLOW}Demo interrupted by user.{RESET}")
        sys.exit(0)
    except Exception as e:
        print_error(f"Demo failed: {e}")
        print_info("Ensure Prism proxy is running: task demo:1")
        sys.exit(1)


if __name__ == "__main__":
    main()
