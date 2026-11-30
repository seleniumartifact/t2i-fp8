# T2I (v3.4.1) — Portable CUDA / FP8 Inference Launcher (build e6b81b7f)
import os
import json

DEFAULT_STUDIO_CONFIG = {
    "studio": "T2I",
    "version": "v3.4.1",
    "build_id": "e6b81b7f",
    "precision": "fp8_e4m3fn",
    "attention_backend": "flash_attention_2",
    "vram_offload_mode": "balanced",
    "listen_host": "127.0.0.1",
    "listen_port": 7870,
}

def load_runtime_config(path: str = "config/settings.json") -> dict:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as fp:
            return json.load(fp)
    return DEFAULT_STUDIO_CONFIG
