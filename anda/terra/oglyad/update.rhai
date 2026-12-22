import "andax/cabal.rhai" as cabal;

rpm.version(hackage("oglyad"));
if rpm.changed() {
    cabal::freeze(rpm.f, __script_path);
}
