# birdpix (MVP-α)


CLI to convert bird photos into **pixel avatars** with **transparent background** and **anime-style black outlines**.


## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -U pip
pip install -e . # uses pyproject.toml
# Put a few images into ./samples/
birdpix samples/ --out out/ --size 128 --palette 24 --stroke 2 --inner-lines

Get-ChildItem -Recurse -Include __pycache__ | Remove-Item -Recurse -Force
pip uninstall -y birdpix
pip install -e . --no-deps
