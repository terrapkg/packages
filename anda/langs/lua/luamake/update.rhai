rpm.version(gh("actboy168/luamake"));

if rpm.changed() {
    rpm.submodules(gh_submodules("actboy168/luamake", tag));
}
