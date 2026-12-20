let tag = gh("B-Lang-org/bsc");
rpm.version(tag);
if rpm.changed() {
  rpm.submodules(gh_submodules("B-Lang-org/bsc", tag));
}
