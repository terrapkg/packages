project pkg {
    rpm {
      spec = "falcond-gui.spec"
    }
    labels {
      macros = "__urlhelper_localopts --user-agent rpmdev-spectool"
    }
}
