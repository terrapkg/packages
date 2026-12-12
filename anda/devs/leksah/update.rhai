import "andax/cabal.rhai" as cabal;

let commit = gh_commit("leksah/leksah");
rpm.global("commit", commit);
if rpm.changed() {
    rpm.global("ver", find(`(?m)^version:\s*([\d.]+)`, gh_rawfile("leksah/leksah", commit, "leksah/leksah.cabal"), 1));
    rpm.global("commit_date", date());
    let project = gh_rawfile("leksah/leksah", commit, "cabal.project");
    rpm.global("submodule_vendor_reflex_dom", cabal::source_repo_tag(project, "https://github.com/ghcjs/reflex-dom"));
    rpm.global("submodule_vendor_ffcabal", cabal::source_repo_tag(project, "https://github.com/leksah/ffcabal"));
    rpm.release();
    cabal::freeze(rpm.f, __script_path);
}
