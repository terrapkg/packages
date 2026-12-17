let tag = gh_tag("zotero/zotero");
rpm.version(tag);
if rpm.changed() {
  rpm.submodules(gh_submodules("zotero/zotero", tag));
}
