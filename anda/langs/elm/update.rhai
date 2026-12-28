import "andax/cabal.rhai" as cabal;

rpm.version(gh("elm/compiler"));
if rpm.changed() {
    cabal::freeze(rpm.f, __script_path);
}
