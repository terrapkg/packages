let tag = gitlab_tag("42073614");
rpm.version(tag);
if rpm.changed() {
  rpm.submodules(gitlab_submodules("surfer-project/surfer", tag));
}
