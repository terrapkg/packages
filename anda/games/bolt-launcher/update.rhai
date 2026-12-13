let tag = codeberg("Adamcake/Bolt");
rpm.version(tag);
if rpm.changed() {
  rpm.submodules(codeberg_submodules("Adamcake/Bolt", tag));
}
