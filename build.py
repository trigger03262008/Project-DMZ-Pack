"""Build the Forge 1.20.1 datapack with Python's standard library."""
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent


def build():
    paths = [ROOT / "pack.mcmeta", ROOT / "README.txt"]
    paths.extend(sorted(p for p in (ROOT / "data").rglob("*") if p.is_file()))
    files = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in paths}
    docs = {k: json.loads(v) for k, v in files.items() if k.endswith((".json", ".mcmeta"))}
    if docs["pack.mcmeta"]["pack"]["pack_format"] != 15:
        raise ValueError("Expected pack_format 15")
    for name, doc in docs.items():
        if "/recipes/" in name:
            if not doc.get("type") or not (doc.get("result") or doc.get("results")):
                raise ValueError(name)
            result = doc.get("result")
            if (result.get("item") if isinstance(result, dict) else result) == "tfmg:blast_furnace_reinforcement":
                raise ValueError("Keep TFMG reinforcement recipes unchanged")
        if "/advancements/" in name and doc.get("parent", "").startswith("dmzsteel:"):
            docs["data/dmzsteel/advancements/" + doc["parent"].split(":")[1] + ".json"]
    for entry in docs["data/forge/loot_modifiers/global_loot_modifiers.json"]["entries"]:
        ns, path = entry.split(":")
        if f"data/{ns}/loot_modifiers/{path}.json" not in docs:
            raise ValueError(entry)
    for required in ("recipes/refine_iron.json", "functions/kit.mcfunction", "advancements/steel.json"):
        if "data/dmzsteel/" + required not in files:
            raise ValueError(required)
    dest = ROOT / "dist" / "Project-DMZ-Pack.zip"
    dest.parent.mkdir(exist_ok=True)
    with ZipFile(dest, "w") as z:
        for name, content in files.items():
            z.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)
    with ZipFile(dest) as z:
        if z.testzip() or any(z.read(k) != v for k, v in files.items()):
            raise ValueError("Archive validation failed")
    print(dest, len(files), "files")


if __name__ == "__main__":
    build()
