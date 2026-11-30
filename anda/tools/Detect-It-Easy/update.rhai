let tag = gh("horsicq/DIE-engine");
rpm.version(tag);
if rpm.changed() {
    rpm.submodules(gh_submodules("horsicq/DIE-engine", tag));
}
