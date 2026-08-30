#!/usr/bin/env python3

import sys
from pathlib import Path

source = Path(sys.argv[1])
output = Path(sys.argv[2])
name = source.name.replace(".", "_").replace("-", "_")
data = source.read_bytes()
values = [f"0x{byte:02x}" for byte in data]
rows = ["  " + ", ".join(values[i:i + 12]) for i in range(0, len(values), 12)]
output.write_text(
    f"unsigned char {name}[] = {{\n{',\n'.join(rows)}\n}};\n"
    f"unsigned int {name}_len = {len(data)};\n"
)
