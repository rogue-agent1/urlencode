#!/usr/bin/env python3
"""urlencode - URL encoding/decoding and query string parser.

Single-file, zero-dependency CLI.
"""

import sys
import argparse
from urllib.parse import quote, unquote, urlencode as _urlencode, parse_qs, urlparse, urlunparse


def cmd_encode(args):
    text = " ".join(args.text) if args.text else sys.stdin.read().strip()
    print(quote(text, safe=args.safe))


def cmd_decode(args):
    text = " ".join(args.text) if args.text else sys.stdin.read().strip()
    print(unquote(text))


def cmd_parse(args):
    url = args.url
    p = urlparse(url)
    print(f"  Scheme:   {p.scheme}")
    print(f"  Host:     {p.hostname}")
    if p.port: print(f"  Port:     {p.port}")
    print(f"  Path:     {p.path}")
    if p.query:
        print(f"  Query:    {p.query}")
        params = parse_qs(p.query)
        for k, v in params.items():
            for val in v:
                print(f"    {k} = {val}")
    if p.fragment:
        print(f"  Fragment: {p.fragment}")


def cmd_build(args):
    """Build query string from key=value pairs."""
    params = {}
    for pair in args.params:
        if "=" in pair:
            k, v = pair.split("=", 1)
            params[k] = v
        else:
            params[pair] = ""
    print(_urlencode(params))


def main():
    p = argparse.ArgumentParser(prog="urlencode", description="URL encoding/decoding and query parsing")
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("encode", aliases=["e"], help="URL-encode text")
    s.add_argument("text", nargs="*")
    s.add_argument("-s", "--safe", default="", help="Characters to not encode")
    s = sub.add_parser("decode", aliases=["d"], help="URL-decode text")
    s.add_argument("text", nargs="*")
    s = sub.add_parser("parse", help="Parse URL into components")
    s.add_argument("url")
    s = sub.add_parser("build", help="Build query string from key=value pairs")
    s.add_argument("params", nargs="+")
    args = p.parse_args()
    if not args.cmd: p.print_help(); return 1
    cmds = {"encode": cmd_encode, "e": cmd_encode, "decode": cmd_decode, "d": cmd_decode, "parse": cmd_parse, "build": cmd_build}
    return cmds[args.cmd](args) or 0


if __name__ == "__main__":
    sys.exit(main())
