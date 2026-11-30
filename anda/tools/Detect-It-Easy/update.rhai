rpm.version(gh("horsicq/DIE-engine"));
if rpm.changed() {
    rpm.submodules(gh_submodules("horsicq/DIE-engine", tag));
}
