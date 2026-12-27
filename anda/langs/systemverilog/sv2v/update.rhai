import "andax/cabal.rhai" as cabal;

rpm.version(hackage("sv2v"));
if rpm.changed() {
    cabal::freeze(rpm.f, __script_path);
}
