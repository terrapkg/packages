rpm.version(gh("itsjunetime/tdf"));

if rpm.changed() {
    rpm.submodules(gh_submodules("itsjunetime/tdf", tag));
}
