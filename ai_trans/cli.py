from __future__ import annotations

import argparse
import sys

from .config import env_override, get_paths, load_config, save_config
from .engine import list_engines
from .logging import setup_logging
from .service import translate_and_output, translate_selection_notify_only
from .doctor import run_doctor


def cmd_config_path() -> int:
    print(get_paths().config_file)
    return 0


def cmd_log_path() -> int:
    print(get_paths().log_file)
    return 0


def cmd_engines_list() -> int:
    for name in list_engines():
        print(name)
    return 0


def cmd_engine_set(name: str) -> int:
    if name not in list_engines():
        print(f"Unknown engine: {name}", file=sys.stderr)
        return 1
    cfg = load_config()
    cfg.setdefault("engine", {})["default"] = name
    save_config(cfg)
    print(f"Engine set to {name}")
    return 0


def cmd_translate() -> int:
    cfg = env_override(load_config())
    try:
        result = translate_selection_notify_only(cfg)
    except Exception as exc:
        print(f"Translation failed: {exc}", file=sys.stderr)
        return 1
    print(result)
    return 0


def cmd_doctor() -> int:
    print(run_doctor())
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="ai-trans")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("translate")
    sub.add_parser("doctor")

    config = sub.add_parser("config")
    config_sub = config.add_subparsers(dest="subcommand")
    config_sub.add_parser("path")

    log = sub.add_parser("log")
    log_sub = log.add_subparsers(dest="subcommand")
    log_sub.add_parser("path")

    engines = sub.add_parser("engines")
    engines_sub = engines.add_subparsers(dest="subcommand")
    engines_sub.add_parser("list")

    engine = sub.add_parser("engine")
    engine_sub = engine.add_subparsers(dest="subcommand")
    set_parser = engine_sub.add_parser("set")
    set_parser.add_argument("name")

    return parser


def app() -> None:
    setup_logging()
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "translate":
        sys.exit(cmd_translate())
    if args.command == "doctor":
        sys.exit(cmd_doctor())
    if args.command == "config" and args.subcommand == "path":
        sys.exit(cmd_config_path())
    if args.command == "log" and args.subcommand == "path":
        sys.exit(cmd_log_path())
    if args.command == "engines" and args.subcommand == "list":
        sys.exit(cmd_engines_list())
    if args.command == "engine" and args.subcommand == "set":
        sys.exit(cmd_engine_set(args.name))

    parser.print_help()
    sys.exit(1)
