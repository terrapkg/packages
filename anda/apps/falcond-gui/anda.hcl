project pkg {
    rpm {
      spec = "falcond-gui.spec"
      macros = {
        __urlhelper_localopts = "--user-agent rpmdev-spectool"
      }
    }
}
