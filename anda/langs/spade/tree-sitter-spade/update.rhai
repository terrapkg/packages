rpm.global("commit", codeberg_commit("spade-lang/tree-sitter-spade"));
if rpm.changed() {
    rpm.global("commitdate", date());
    rpm.release();
}
