let release = get("https://api.github.com/repos/RPCS3/rpcs3-binaries-linux/releases/latest").json();
release.name.trim();
if !release.name.is_empty() {
  rpm.global("ver", release.name);
}

if rpm.changed() {
  let c = release.tag_name;
  c.crop(6);
  rpm.submodules(gh_submodules("RPCS3/rpcs3", c));
  rpm.global("commit", c);
  rpm.global("llvm_major", find(`LLVM_COMPILER_VER: '([\d.]+)'`, gh_rawfile("RPCS3/rpcs3", "master", ".github/workflows/rpcs3.yml"), 1));
  rpm.release();
}
