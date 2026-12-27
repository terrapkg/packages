rpm.global("commit", gh_commit("regularhunter/libfreeaptx"));
if rpm.changed() {
    rpm.release();
    rpm.global("commit_date", date());
    rpm.global("ver", gh_tag("pali/libopenaptx"));
}
