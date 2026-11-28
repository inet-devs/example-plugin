import subprocess
import sys
from pathlib import Path

def bundle_plugin(plugin_path: str):
    plugin_dir = Path(plugin_path).resolve()
    req_file = plugin_dir / "requirements.txt"
    lib_dir = plugin_dir / "lib"

    if not req_file.exists():
        print(f"No requirements.txt found in {plugin_dir}")
        return

    lib_dir.mkdir(parents=True, exist_ok=True)

    print(f"Bundling dependencies for plugin: {plugin_dir.name}...")
    try:
        subprocess.check_call([
            sys.executable, "-m", "pip", "install",
            "-r", str(req_file),
            "--target", str(lib_dir),
            "--no-compile", "--quiet"
        ])
        print(f"Successfully bundled dependencies into: {lib_dir}")
    except Exception as e:
        print(f"Failed to bundle plugin dependencies: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python bundle_plugin.py <path_to_plugin_folder>")
    else:
        bundle_plugin(sys.argv[1])