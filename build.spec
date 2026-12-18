from pathlib import Path

project_root = Path(SPECPATH)
assets_dir = project_root / "assets"

datas = [(str(project_root / name), ".")
         for name in ("config.json", "README.md")]
datas.extend(
    (str(asset), "assets")
    for asset in sorted(assets_dir.iterdir())
    if asset.is_file()
)

a = Analysis(
    [str(project_root / "pac-man.py")],
    pathex=[str(project_root)],
    binaries=[],
    datas=datas,
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["mypy"],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="Pac-Man",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    contents_directory=".",
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    name="Pac-Man",
)
