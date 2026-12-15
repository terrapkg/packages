project pkg {
    rpm {
      spec = "falcond.spec"
    }
    labels {
      macros = "__urlhelper_localopts --user-agent rpmdev-spectool"
    }
}
