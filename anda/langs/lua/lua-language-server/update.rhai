rpm.version(gh("LuaLS/lua-language-server"));

if rpm.changed() {
    rpm.submodules(gh_submodules("LuaLS/lua-language-server", tag));
}
