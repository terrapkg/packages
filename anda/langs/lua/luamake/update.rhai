let tag = gh("actboy168/luamake");
rpm.version(tag);
if rpm.changed() {
  rpm.submodules(gh_submodules("actboy168/luamake", tag));
}
