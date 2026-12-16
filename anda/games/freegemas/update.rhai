let tag = gh("josetomastocino/freegemas");
rpm.version(tag);
if rpm.changed() {
  rpm.submodules(gh_submodules("josetomastocino/freegemas", tag));
}
