project pkg {
    arches = ["x86_64"]
  rpm {
    spec = "ivsc-firmware.spec"
  }
  labels {
    oglyad_ignore = "no-autoupdate"
  }
}
