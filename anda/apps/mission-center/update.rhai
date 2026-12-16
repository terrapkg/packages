let tag = gitlab_tag("44426042");
rpm.version(tag);
if rpm.changed() {
  rpm.submodules(gitlab_tag_submodules("mission-center-devs/mission-center", tag));
}
