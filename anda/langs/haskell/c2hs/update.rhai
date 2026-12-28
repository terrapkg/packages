import "andax/cabal.rhai" as cabal;

rpm.version(hackage("c2hs"));
if rpm.changed() {
    cabal::freeze(rpm.f, __script_path);
}
