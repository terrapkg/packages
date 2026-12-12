rpm.version(codeberg("Adamcake/Bolt"));

if rpm.changed() {
    rpm.submodules(codeberg_submodules("Adamcake/Bolt", tag));
}
