project pkg {
    rpm {
      spec = "falcond.spec"
      macros {
        urlhelper = "__urlhelper_localopts --user-agent rpmdev-spectool"
      }
    }
}
