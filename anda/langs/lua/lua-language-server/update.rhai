let tag = gh("LuaLS/lua-language-server");
rpm.version(tag);
if rpm.changed() {
  rpm.submodules(gh_submodules("LuaLS/lua-language-server", tag));
}
