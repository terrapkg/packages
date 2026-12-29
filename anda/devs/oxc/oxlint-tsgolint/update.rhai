let tag = gh("oxc-project/tsgolint");
rpm.version(tag);

if rpm.changed() {
  rpm.submodules(gh_submodules("oxc-project/tsgolint", tag));
}
