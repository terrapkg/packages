rpm.version(gh("josetomastocino/freegemas"));
if rpm.changed() {
    rpm.submodules(gh_submodules("josetomastocino/freegemas", tag));
}
