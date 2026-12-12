rpm.version(gh("B-Lang-org/bsc"));

if rpm.changed() {
    rpm.submodules(gh_submodules("B-Lang-org/bsc", tag));
}
