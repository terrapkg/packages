rpm.version(gh_tag("zotero/zotero"));

if rpm.changed() {
    rpm.submodules(gh_submodules("zotero/zotero", tag));
}
