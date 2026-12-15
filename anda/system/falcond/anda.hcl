project pkg {
    rpm {
      spec = "falcond.spec"
      macros 1 {
         __urlhelper_localopts = "--user-agent rpmdev-spectool"
      }
    }
}
