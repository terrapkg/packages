let tag = gh("nim-lang/nimble");
rpm.version(tag);

if rpm.changed() {
  gh_submodules("nim-lang/nimble", tag);
}
