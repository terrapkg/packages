import "andax/cabal.rhai" as cabal;

let commit = gh_commit("leksah/leksah");
rpm.global("commit", commit);
if rpm.changed() {
    rpm.global("ver", find(`(?m)^version:\s*([\d.]+)`, gh_rawfile("leksah/leksah", commit, "leksah/leksah.cabal"), 1));
    rpm.global("commit_date", date());
    let project = gh_rawfile("leksah/leksah", commit, "cabal.project");
    rpm.global("submodule_vendor_reflex_dom", find(`(?m)^\s*location:\s*https://github\.com/ghcjs/reflex-dom\s+tag:\s*([0-9a-f]{40})`, project, 1));
    rpm.global("submodule_vendor_ffcabal", find(`(?m)^\s*location:\s*https://github\.com/leksah/ffcabal\s+tag:\s*([0-9a-f]{40})`, project, 1));
    rpm.release();
    cabal::freeze(rpm.f, __script_path);
}
