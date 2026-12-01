let server = find(`version = "([\d.]+)"`, gh_rawfile("FyraLabs/subatomic", "main", "Cargo.toml"), 1));
let cli = find(`version = "([\d.]+)"`, gh_rawfile("FyraLabs/subatomic", "main", "crates/satm/Cargo.toml"), 1));
let kiritan = find(`version = "([\d.]+)"`, gh_rawfile("FyraLabs/subatomic", "main", "crates/kiritan/Cargo.toml"), 1));

rpm.version(server);
if rpm.changed() {
  rpm.global("satm_version", cli);
  rpm.global("kiritan_version", kiritan);
}
