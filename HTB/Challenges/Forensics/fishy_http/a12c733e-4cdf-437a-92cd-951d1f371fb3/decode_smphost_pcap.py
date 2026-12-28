#!/usr/bin/env python3
"""
Decode smphost/MyProject HTTP C2 traffic from a PCAP/PCAPNG file.

Requirements:
    sudo apt install tshark
    # No third-party Python package is required.

Usage:
    python3 decode_smphost_pcap.py capture.pcapng
    python3 decode_smphost_pcap.py capture.pcapng --show-http
    python3 decode_smphost_pcap.py capture.pcapng -o decoded.txt
"""

from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import parse_qs, unquote_plus


TAG_TO_HEX = {
    "cite": "0",
    "h1": "1",
    "p": "2",
    "a": "3",
    "img": "4",
    "ul": "5",
    "ol": "6",
    "button": "7",
    "div": "8",
    "span": "9",
    "label": "a",
    "textarea": "b",
    "nav": "c",
    "d": "d",
    "i": "e",
    "blockquote": "f",
}

BODY_RE = re.compile(r"<body\b[^>]*>(.*?)</body\s*>", re.I | re.S)
OPENING_TAG_RE = re.compile(r"<\s*([A-Za-z][\w:-]*)\b[^>]*>", re.I)


def run_tshark(pcap: Path) -> list[str]:
    """Use tshark to reassemble HTTP bodies and return tab-separated records."""
    if shutil.which("tshark") is None:
        raise RuntimeError(
            "tshark nahi mila. Install karein: sudo apt install tshark"
        )

    command = [
        "tshark",
        "-r", str(pcap),
        "-o", "tcp.desegment_tcp_streams:TRUE",
        "-o", "http.desegment_body:TRUE",
        "-Y", "http",
        "-T", "fields",
        "-E", "separator=\t",
        "-E", "quote=d",
        "-E", "occurrence=a",
        "-e", "frame.number",
        "-e", "ip.src",
        "-e", "tcp.srcport",
        "-e", "ip.dst",
        "-e", "tcp.dstport",
        "-e", "http.request.method",
        "-e", "http.request.uri",
        "-e", "http.response.code",
        "-e", "http.content_type",
        "-e", "http.file_data",
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        errors="replace",
        check=False,
    )

    if result.returncode != 0:
        raise RuntimeError(f"tshark error:\n{result.stderr.strip()}")

    return result.stdout.splitlines()


def clean_tshark_field(value: str) -> str:
    """Remove tshark CSV-style quotes and unescape doubled quotes."""
    value = value.strip()
    if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
        value = value[1:-1].replace('""', '"')
    return value


def decode_file_data(raw_field: str) -> bytes:
    """
    tshark normally prints http.file_data as hex bytes.
    Multiple occurrences can be comma-separated.
    """
    raw_field = clean_tshark_field(raw_field)
    if not raw_field:
        return b""

    # Keep only hexadecimal characters. This handles colon/comma separated forms.
    compact = re.sub(r"[^0-9A-Fa-f]", "", raw_field)
    if len(compact) % 2:
        compact = compact[:-1]

    try:
        return bytes.fromhex(compact)
    except ValueError:
        return raw_field.encode("utf-8", errors="replace")


def extract_encoded_tags(text: str) -> tuple[str, list[str], list[str]]:
    """
    Convert known opening HTML tags to a hexadecimal string.

    Returns:
        hex_string, recognized_tags, unknown_tags
    """
    text = html.unescape(text)
    body_match = BODY_RE.search(text)
    target = body_match.group(1) if body_match else text

    recognized: list[str] = []
    unknown: list[str] = []
    hex_chars: list[str] = []

    for match in OPENING_TAG_RE.finditer(target):
        tag = match.group(1).lower()

        # Structural tags should not become encoded nibbles.
        if tag in {"html", "head", "body", "meta", "title", "script", "style",
                   "form", "input", "br", "link"}:
            continue

        if tag in TAG_TO_HEX:
            recognized.append(tag)
            hex_chars.append(TAG_TO_HEX[tag])
        else:
            unknown.append(tag)

    return "".join(hex_chars), recognized, unknown


def decode_hex_payload(hex_string: str) -> tuple[bytes, str]:
    """Decode hex to bytes and provide a readable text representation."""
    if not hex_string:
        return b"", ""

    if len(hex_string) % 2:
        return b"", f"[odd-length hex: {hex_string}]"

    try:
        decoded = bytes.fromhex(hex_string)
    except ValueError:
        return b"", f"[invalid hex: {hex_string}]"

    # Commands/output are normally UTF-8 or ASCII.
    text = decoded.decode("utf-8", errors="replace")
    return decoded, text


def find_feedback_values(body_text: str) -> list[str]:
    """Extract all feedback parameters from URL-encoded POST data."""
    candidates = [body_text]

    # Sometimes the entire body is itself percent encoded.
    decoded_once = unquote_plus(body_text)
    if decoded_once != body_text:
        candidates.append(decoded_once)

    values: list[str] = []
    for candidate in candidates:
        parsed = parse_qs(candidate, keep_blank_values=True)
        values.extend(parsed.get("feedback", []))

    # Fallback for malformed captures.
    if not values:
        match = re.search(r"(?:^|&)feedback=([^&]*)", body_text, re.I | re.S)
        if match:
            values.append(unquote_plus(match.group(1)))

    # Preserve order while removing duplicates.
    return list(dict.fromkeys(values))


def printable_preview(data: bytes, limit: int = 500) -> str:
    text = data.decode("utf-8", errors="replace")
    if len(text) > limit:
        return text[:limit] + f"\n...[truncated, total {len(text)} chars]"
    return text


def analyze_record(fields: list[str], show_http: bool) -> str | None:
    fields += [""] * (10 - len(fields))
    (
        frame_no, src, sport, dst, dport,
        method, uri, response_code, content_type, file_data
    ) = map(clean_tshark_field, fields[:10])

    body_bytes = decode_file_data(file_data)
    body_text = body_bytes.decode("utf-8", errors="replace")

    if not method and not response_code and not body_bytes:
        return None

    direction = f"{src}:{sport} -> {dst}:{dport}"
    heading_bits = [f"[Frame {frame_no or '?'}]", direction]

    if method:
        heading_bits.append(f"{method} {uri}")
    elif response_code:
        heading_bits.append(f"HTTP response {response_code}")
    else:
        heading_bits.append("HTTP")

    sections = [" ".join(heading_bits)]

    decoded_any = False

    # Server response: encoded command hidden inside HTML tags.
    if body_text and (response_code or "<body" in body_text.lower()):
        hex_string, tags, unknown = extract_encoded_tags(body_text)
        decoded_bytes, decoded_text = decode_hex_payload(hex_string)

        if hex_string and decoded_bytes:
            decoded_any = True
            sections.extend([
                "  Type       : server -> client encoded command/data",
                f"  Tags       : {' '.join(tags)}",
                f"  Hex        : {hex_string}",
                "  Decoded    :",
                indent(decoded_text),
            ])

        if unknown and show_http:
            sections.append(f"  Unknown tags: {', '.join(unknown)}")

    # Client POST: encoded command output is normally in feedback=...
    if method.upper() == "POST" and body_text:
        feedback_values = find_feedback_values(body_text)

        for index, feedback in enumerate(feedback_values, start=1):
            feedback = html.unescape(unquote_plus(feedback))
            hex_string, tags, unknown = extract_encoded_tags(feedback)
            decoded_bytes, decoded_text = decode_hex_payload(hex_string)

            if hex_string and decoded_bytes:
                decoded_any = True
                suffix = f" #{index}" if len(feedback_values) > 1 else ""
                sections.extend([
                    f"  Type       : client -> server encoded output{suffix}",
                    f"  Tags       : {' '.join(tags)}",
                    f"  Hex        : {hex_string}",
                    "  Decoded    :",
                    indent(decoded_text),
                ])

            if unknown and show_http:
                sections.append(f"  Unknown feedback tags: {', '.join(unknown)}")

    if show_http and body_bytes:
        sections.extend([
            "  Raw HTTP body:",
            indent(printable_preview(body_bytes)),
        ])

    # In normal mode, suppress unrelated HTTP packets.
    if not decoded_any and not show_http:
        return None

    return "\n".join(sections)


def indent(text: str, prefix: str = "    ") -> str:
    if not text:
        return prefix + "[empty]"
    return "\n".join(prefix + line for line in text.splitlines())


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Decode smphost/MyProject HTML-tag encoded HTTP traffic."
    )
    parser.add_argument("pcap", type=Path, help="Input .pcap or .pcapng file")
    parser.add_argument(
        "-o", "--output",
        type=Path,
        help="Save decoded report to this text file",
    )
    parser.add_argument(
        "--show-http",
        action="store_true",
        help="Also display unrelated/raw HTTP bodies",
    )
    args = parser.parse_args()

    if not args.pcap.is_file():
        print(f"Error: file not found: {args.pcap}", file=sys.stderr)
        return 1

    try:
        lines = run_tshark(args.pcap)
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    reports: list[str] = []
    for line in lines:
        report = analyze_record(line.split("\t"), args.show_http)
        if report:
            reports.append(report)

    if reports:
        final = ("\n" + "=" * 90 + "\n").join(reports)
    else:
        final = (
            "No decodable smphost HTTP payload was found.\n"
            "Try --show-http to inspect all reconstructed HTTP bodies."
        )

    print(final)

    if args.output:
        args.output.write_text(final + "\n", encoding="utf-8")
        print(f"\nSaved report: {args.output}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
