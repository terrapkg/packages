rpm.version(gh_tag("zotero/zotero"));
rpm.submodules(gh_submodules("zotero/zotero", tag), #{ ignore: ["app/modules/zotero-word-for-mac-integration", "app/modules/zotero-word-for-windows-integration"] });
