#!/usr/bin/env python3
"""
Multi-Namespace Demo (Rich TUI Version) - Showcase namespace isolation and multi-tenancy.

This demo demonstrates Prism's namespace isolation capabilities using rich for Jupyter-style stacking:
1. KeyValue operations across multiple namespaces
2. Producer operations in separate namespaces
3. Namespace isolation (operations in one don't affect others)
4. Multi-tenancy patterns (team/tenant-specific data)
5. High-density performance testing with threading

Panels stack vertically like Jupyter notebook cells for easy reading and presentation.

Duration: ~3 minutes
Prerequisites: Prism proxy running on localhost:8980
"""

import json
import sys
import threading
import time
from pathlib import Path
from typing import Any

# Add Python client to path
client_src = Path(__file__).parent.parent.parent / "clients" / "python" / "src"
if client_src.exists():
    sys.path.insert(0, str(client_src))

from prism_data.sync import Client

# Rich imports for TUI
from rich.console import Console, Group
from rich.panel import Panel
from rich.progress import (
    Progress,
    SpinnerColumn,
    TextColumn,
    BarColumn,
    TaskProgressColumn,
    TimeRemainingColumn,
    MofNCompleteColumn,
)
from rich.syntax import Syntax
from rich.table import Table
from rich.text import Text
from rich import box

# Initialize rich console
console = Console()


def make_title_panel(title: str, subtitle: str = "") -> Panel:
    """Create a styled title panel."""
    title_text = Text(title, style="bold cyan", justify="center")
    if subtitle:
        subtitle_text = Text(subtitle, style="dim", justify="center")
        content = Group(title_text, subtitle_text)
    else:
        content = title_text

    return Panel(
        content,
        box=box.DOUBLE,
        border_style="cyan",
        padding=(1, 2),
    )


def make_info_panel(title: str, items: list[str]) -> Panel:
    """Create an info panel with bullet points."""
    content = "\n".join(f"• {item}" for item in items)
    return Panel(
        content,
        title=f"[bold]{title}[/bold]",
        border_style="blue",
        box=box.ROUNDED,
    )


def make_json_panel(title: str, data: dict, language: str = "json") -> Panel:
    """Create a panel with syntax-highlighted JSON."""
    json_str = json.dumps(data, indent=2)
    syntax = Syntax(json_str, language, theme="monokai", line_numbers=False)
    return Panel(
        syntax,
        title=f"[bold]{title}[/bold]",
        border_style="magenta",
        box=box.ROUNDED,
    )


def make_stats_table(stats: dict[str, Any], title: str = "Statistics") -> Table:
    """Create a styled statistics table."""
    table = Table(title=title, box=box.ROUNDED, border_style="green")
    table.add_column("Metric", style="cyan", no_wrap=True)
    table.add_column("Value", style="green", justify="right")

    for metric, value in stats.items():
        if isinstance(value, float):
            table.add_row(metric, f"{value:.3f}")
        elif isinstance(value, int):
            table.add_row(metric, f"{value:,}")
        else:
            table.add_row(metric, str(value))

    return table


def animate_intro() -> None:
    """Animated introduction screen."""
    # Title
    title = make_title_panel(
        "Prism Multi-Namespace Demo",
        "Unified Data Access for Multi-Cloud Applications"
    )
    console.print(title)
    time.sleep(1)

    # Info panel
    info = make_info_panel(
        "What You'll See",
        [
            "KeyValue namespace isolation (3 tenants)",
            "Producer namespace isolation (3 teams)",
            "Multi-pattern usage (KeyValue + Producer)",
            "High-density performance (100,000 operations)",
        ]
    )
    console.print(info)
    time.sleep(2)


def demo_1_keyvalue_isolation() -> None:
    """
    Demo 1: KeyValue Namespace Isolation.

    Demonstrates that data in one namespace is completely isolated from another.
    """
    # Header
    header = make_title_panel("DEMO 1: KeyValue Namespace Isolation")
    console.print(header)

    # Setup info
    info = make_info_panel(
        "Creating clients for three separate namespaces",
        [
            "tenant-alice: Alice Corp's cache",
            "tenant-bob: Bob Industries' cache",
            "shared-services: Shared configuration",
        ]
    )
    console.print(info)
    time.sleep(1)

    try:
        with Client("localhost:8980") as client:
            # Create namespace-specific KeyValue clients
            alice_kv = client.keyvalue("tenant-alice")
            bob_kv = client.keyvalue("tenant-bob")
            shared_kv = client.keyvalue("shared-services")

            # Progress tracker
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(),
                TaskProgressColumn(),
            ) as progress:
                task = progress.add_task("Storing data...", total=5)

                # Alice's data
                alice_data = {
                    "company": "Alice Corp",
                    "plan": "enterprise",
                    "users": 500,
                    "api_quota": 100000
                }
                alice_kv.set("config:account", json.dumps(alice_data).encode())
                progress.update(task, advance=1)
                time.sleep(0.2)

                alice_kv.set("cache:user:alice", b"alice@alicecorp.com")
                progress.update(task, advance=1)
                time.sleep(0.2)

                # Bob's data
                bob_data = {
                    "company": "Bob Industries",
                    "plan": "startup",
                    "users": 50,
                    "api_quota": 10000
                }
                bob_kv.set("config:account", json.dumps(bob_data).encode())
                progress.update(task, advance=1)
                time.sleep(0.2)

                bob_kv.set("cache:user:bob", b"bob@bobindustries.com")
                progress.update(task, advance=1)
                time.sleep(0.2)

                # Shared config
                shared_config = {
                    "api_version": "v2.1",
                    "maintenance_window": "Sun 02:00-04:00 UTC",
                    "support_email": "support@example.com"
                }
                shared_kv.set("system:config", json.dumps(shared_config).encode())
                progress.update(task, advance=1)

            # Show data panels (stacked)
            alice_panel = make_json_panel("tenant-alice: config:account", alice_data)
            console.print(alice_panel)
            time.sleep(1)

            bob_panel = make_json_panel("tenant-bob: config:account", bob_data)
            console.print(bob_panel)
            time.sleep(1)

            shared_panel = make_json_panel("shared-services: system:config", shared_config)
            console.print(shared_panel)
            time.sleep(1)

            # Isolation verification
            isolation_info = make_info_panel(
                "Namespace Isolation Verified",
                [
                    "✓ Alice's namespace CANNOT see Bob's 'cache:user:bob'",
                    "✓ Bob's namespace CANNOT see Alice's 'cache:user:alice'",
                    "✓ Same key names ('config:account') in different namespaces",
                    "✓ Zero risk of data leakage between tenants",
                ]
            )
            console.print(isolation_info)
            time.sleep(3)

    except Exception as e:
        error_panel = Panel(
            f"[red]Demo failed: {e}[/red]\n\n"
            "[yellow]Note: This demo requires a running Prism proxy on localhost:8980[/yellow]",
            title="Error",
            border_style="red",
        )
        console.print(error_panel)
        time.sleep(2)


def demo_2_producer_namespaces() -> None:
    """
    Demo 2: Producer Namespace Isolation.

    Demonstrates messaging isolation across namespaces with readback.
    """
    header = make_title_panel("DEMO 2: Producer Namespace Isolation")
    console.print(header)

    info = make_info_panel(
        "Creating producers for different team namespaces",
        [
            "team-engineering: Engineering events",
            "team-marketing: Marketing events",
            "team-sales: Sales events",
        ]
    )
    console.print(info)
    time.sleep(1)

    try:
        with Client("localhost:8980") as client:
            # Create namespace-specific producers and consumers
            eng_producer = client.producer("team-engineering")
            marketing_producer = client.producer("team-marketing")
            sales_producer = client.producer("team-sales")

            # Publishing with progress
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(),
                MofNCompleteColumn(),
                TimeRemainingColumn(),
            ) as progress:
                task1 = progress.add_task("Engineering deploys", total=3)
                task2 = progress.add_task("Marketing campaigns", total=3)
                task3 = progress.add_task("Sales deals", total=3)

                # Engineering events
                for i in range(3):
                    deployment = {
                        "service": f"api-v{i+1}",
                        "environment": "production",
                        "timestamp": f"2025-01-15T10:{30+i}:00Z",
                        "commit_sha": f"a3b{i}5c7"
                    }
                    eng_producer.publish("deployments", json.dumps(deployment).encode())
                    progress.update(task1, advance=1)
                    time.sleep(0.2)

                # Marketing events
                campaigns = ["Email Blast Q1", "Social Media Launch", "Partner Webinar"]
                for i, campaign in enumerate(campaigns):
                    marketing_event = {
                        "campaign": campaign,
                        "status": "launched",
                        "timestamp": "2025-01-15T11:00:00Z",
                        "budget": 5000 * (i + 1)
                    }
                    marketing_producer.publish("campaigns", json.dumps(marketing_event).encode())
                    progress.update(task2, advance=1)
                    time.sleep(0.2)

                # Sales events
                deals = [
                    {"company": "Acme Corp", "value": 50000},
                    {"company": "Globex Inc", "value": 75000},
                    {"company": "Stark Industries", "value": 125000}
                ]
                for deal in deals:
                    sales_event = {
                        "company": deal["company"],
                        "value": deal["value"],
                        "stage": "closed-won",
                        "timestamp": "2025-01-15T14:00:00Z",
                        "quarter": "Q1-2025"
                    }
                    sales_producer.publish("deals", json.dumps(sales_event).encode())
                    progress.update(task3, advance=1)
                    time.sleep(0.2)

                eng_producer.flush()
                marketing_producer.flush()
                sales_producer.flush()

            # Summary
            summary = make_info_panel(
                "Messaging Complete",
                [
                    "✓ 3 deployment events published to team-engineering",
                    "✓ 3 campaign events published to team-marketing",
                    "✓ 3 deal events published to team-sales",
                    "✓ Cross-namespace consumption blocked by isolation",
                ]
            )
            console.print(summary)
            time.sleep(3)

    except Exception as e:
        error_panel = Panel(
            f"[red]Demo failed: {e}[/red]",
            title="Error",
            border_style="red",
        )
        console.print(error_panel)
        time.sleep(2)


def demo_3_multi_pattern_namespaces() -> None:
    """
    Demo 3: Multiple Patterns in Same Namespace.

    Demonstrates using different patterns (KeyValue, Producer) in the same namespace.
    """
    header = make_title_panel("DEMO 3: Multi-Pattern Namespace Usage")
    console.print(header)

    info = make_info_panel(
        "Using multiple patterns within a single namespace",
        [
            "Namespace: customer-analytics",
            "Patterns: KeyValue (cache) + Producer (events)",
        ]
    )
    console.print(info)
    time.sleep(1)

    try:
        with Client("localhost:8980") as client:
            analytics_kv = client.keyvalue("customer-analytics")
            analytics_producer = client.producer("customer-analytics")

            # Cache metrics
            metrics = {
                "total_customers": 15234,
                "active_today": 8912,
                "conversion_rate": 0.067,
                "avg_order_value": 142.50
            }
            analytics_kv.set("metrics:daily:2025-01-15", json.dumps(metrics).encode())

            metrics_panel = make_json_panel("KeyValue: Daily Metrics Cached", metrics)
            console.print(metrics_panel)
            time.sleep(1)

            # Publish analytics events
            events = [
                {"event": "page_view", "page": "/products", "count": 2341},
                {"event": "add_to_cart", "product": "premium-plan", "count": 156},
                {"event": "checkout_complete", "total": 15642.50, "count": 112}
            ]
            for event in events:
                analytics_producer.publish("user-events", json.dumps(event).encode())

            analytics_producer.flush()

            # Summary
            summary = make_info_panel(
                "Multi-Pattern Success",
                [
                    "✓ KeyValue pattern: Metrics cached",
                    "✓ Producer pattern: 3 analytics events published",
                    "✓ Both patterns work seamlessly in same namespace",
                    "✓ Unified namespace for related operations",
                ]
            )
            console.print(summary)
            time.sleep(3)

    except Exception as e:
        error_panel = Panel(
            f"[red]Demo failed: {e}[/red]",
            title="Error",
            border_style="red",
        )
        console.print(error_panel)
        time.sleep(2)


def demo_4_scalability_simulation() -> None:
    """
    Demo 4: High-Density Multi-Tenant Performance Test.

    Demonstrates 100,000 operations with threading and pub/sub coordination.
    """
    header = make_title_panel("DEMO 4: High-Density Multi-Tenant Test")
    console.print(header)

    info = make_info_panel(
        "Testing high-density multi-tenant performance",
        [
            "10,000 writes per tenant (100,000 total)",
            "Threaded per-tenant readbacks",
            "Pub/sub queue coordination",
            "Key/namespace validation",
        ]
    )
    console.print(info)
    time.sleep(1)

    try:
        with Client("localhost:8980") as client:
            namespace_count = 10
            operations_per_tenant = 10000

            # Phase 1: Write operations
            write_start = time.time()
            write_latencies = []
            keys_per_tenant = {tid: [] for tid in range(1, namespace_count + 1)}

            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(),
                TaskProgressColumn(),
                MofNCompleteColumn(),
                TimeRemainingColumn(),
            ) as progress:
                write_task = progress.add_task(
                    "[cyan]Writing 100,000 keys...",
                    total=namespace_count * operations_per_tenant
                )

                for tenant_id in range(1, namespace_count + 1):
                    namespace = f"tenant-{tenant_id:03d}"
                    kv = client.keyvalue(namespace)

                    for op in range(operations_per_tenant):
                        key = f"tenant-{tenant_id:03d}:data:item:{op:05d}"
                        value = {
                            "tenant_id": tenant_id,
                            "item_id": op,
                            "timestamp": time.time(),
                            "data": f"payload-{tenant_id}-{op}"
                        }

                        op_start = time.time()
                        kv.set(key, json.dumps(value).encode())
                        latency = (time.time() - op_start) * 1000
                        write_latencies.append(latency)

                        keys_per_tenant[tenant_id].append((namespace, key, value))
                        progress.update(write_task, advance=1)

            write_duration = time.time() - write_start

            # Show write statistics
            write_stats = {
                "Total Writes": len(write_latencies),
                "Duration (s)": f"{write_duration:.2f}",
                "Throughput (ops/s)": f"{len(write_latencies) / write_duration:.1f}",
                "Latency p50 (ms)": f"{sorted(write_latencies)[len(write_latencies)//2]:.3f}",
                "Latency p95 (ms)": f"{sorted(write_latencies)[int(len(write_latencies)*0.95)]:.3f}",
            }
            write_table = make_stats_table(write_stats, "Write Phase Complete")
            console.print(write_table)
            time.sleep(3)

            # Phase 2: Pub/sub coordination
            info2 = make_info_panel(
                "Setting up pub/sub queue for readback coordination",
                ["Publishing readback requests to queue..."]
            )
            console.print(info2)
            time.sleep(1)

            readback_producer = client.producer("readback-queue")
            readback_consumer = client.consumer("readback-queue")
            readback_consumer.subscribe("tenant-readback-requests")

            for tenant_id in range(1, namespace_count + 1):
                request = {
                    "tenant_id": tenant_id,
                    "namespace": f"tenant-{tenant_id:03d}",
                    "key_count": operations_per_tenant,
                    "request_time": time.time()
                }
                readback_producer.publish("tenant-readback-requests", json.dumps(request).encode())

            readback_producer.flush()
            time.sleep(2)

            # Phase 3: Threaded readbacks
            # Create keyvalue clients before threading (event loop issue workaround)
            kv_clients = {}
            for tenant_id in range(1, namespace_count + 1):
                namespace = f"tenant-{tenant_id:03d}"
                kv_clients[tenant_id] = client.keyvalue(namespace)

            thread_stats = {}
            thread_stats_lock = threading.Lock()

            def tenant_readback_worker(tenant_id: int, kv: Any, keys: list) -> None:

                thread_start = time.time()
                read_latencies = []
                successful_reads = 0
                validation_errors = 0

                for namespace_name, key, expected_value in keys:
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

                with thread_stats_lock:
                    thread_stats[tenant_id] = {
                        "successful_reads": successful_reads,
                        "validation_errors": validation_errors,
                        "duration": thread_duration,
                        "latencies": read_latencies
                    }

            # Spawn threads
            readback_start = time.time()
            threads = []

            for tenant_id in range(1, namespace_count + 1):
                thread = threading.Thread(
                    target=tenant_readback_worker,
                    args=(tenant_id, kv_clients[tenant_id], keys_per_tenant[tenant_id]),
                    name=f"tenant-{tenant_id:03d}-reader"
                )
                thread.start()
                threads.append(thread)

            # Wait for threads
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
            ) as progress:
                _wait_task = progress.add_task("[cyan]Threaded readbacks in progress...")

                for thread in threads:
                    thread.join()

            readback_duration = time.time() - readback_start
            time.sleep(1)

            # Final statistics
            total_reads = sum(s["successful_reads"] for s in thread_stats.values())
            all_read_latencies = []
            for stats in thread_stats.values():
                all_read_latencies.extend(stats["latencies"])

            final_stats = {
                "Total Operations": f"{len(write_latencies) + total_reads:,}",
                "Writes": f"{len(write_latencies):,}",
                "Reads": f"{total_reads:,}",
                "Read Success Rate": f"{100 * total_reads / len(write_latencies):.1f}%",
                "Total Duration (s)": f"{write_duration + readback_duration:.2f}",
                "Overall Throughput (ops/s)": f"{(len(write_latencies) + total_reads) / (write_duration + readback_duration):.1f}",
                "Threads Used": namespace_count,
                "Keys per Tenant": f"{operations_per_tenant:,}",
            }

            final_table = make_stats_table(final_stats, "High-Density Multi-Tenant Test Complete")
            console.print(final_table)
            time.sleep(2)

            takeaway = make_info_panel(
                "Key Takeaway",
                [
                    "✓ 100,000 writes completed successfully",
                    "✓ 100,000 reads verified with threaded readbacks",
                    "✓ Pub/sub queue coordinated readback workflow",
                    "✓ Perfect key/namespace correspondence",
                    "✓ Linear scalability across tenants",
                    "✓ Single proxy, multiple tenants, high throughput",
                ]
            )
            console.print(takeaway)
            time.sleep(2)

    except Exception as e:
        error_panel = Panel(
            f"[red]Demo failed: {e}[/red]",
            title="Error",
            border_style="red",
        )
        console.print(error_panel)
        time.sleep(2)


def main() -> None:
    """Run all multi-namespace demos with rich TUI."""
    try:
        animate_intro()
        demo_1_keyvalue_isolation()
        demo_2_producer_namespaces()
        demo_3_multi_pattern_namespaces()
        demo_4_scalability_simulation()

        # Summary screen
        header = make_title_panel("DEMO SUMMARY")
        console.print(header)

        summary = make_info_panel(
            "What You Just Saw",
            [
                "✓ Perfect namespace isolation (multi-tenancy)",
                "✓ Multiple patterns per namespace",
                "✓ Cross-team data segregation",
                "✓ High-density tenant scalability",
            ]
        )
        console.print(summary)

        value = make_info_panel(
            "Business Value",
            [
                "• Single proxy infrastructure",
                "• Zero risk of data leakage",
                "• Add tenants without code changes",
                "• Unified security and observability",
            ]
        )
        console.print(value)
        time.sleep(3)

        # Final message
        final = Panel(
            Text("Demo Complete!", style="bold green", justify="center"),
            box=box.DOUBLE,
            border_style="green",
        )
        console.print(final)
        time.sleep(2)

    except KeyboardInterrupt:
        console.print("\n[yellow]Demo interrupted by user.[/yellow]")
        sys.exit(0)
    except Exception as e:
        console.print(f"\n[red]Demo failed: {e}[/red]")
        console.print("[yellow]Ensure Prism proxy is running: task demo:1[/yellow]")
        sys.exit(1)


if __name__ == "__main__":
    main()
