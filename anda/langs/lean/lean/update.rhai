let v = gh("leanprover/lean4");
rpm.version(v);

if rpm.changed() {
    rpm.global("mimalloc_ver", find(`GIT_TAG v([\d.]+)`, gh_rawfile("leanprover/lean4", v, "CMakeLists.txt"), 1));
}
