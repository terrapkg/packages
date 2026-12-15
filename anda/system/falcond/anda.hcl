project pkg {
    rpm {
      spec = "falcond.spec"
      macros = {
        __urlhelper_localopts = "--user-agent rpmdev-spectool"
      }
    }
}
