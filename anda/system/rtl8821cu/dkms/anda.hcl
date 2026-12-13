project pkg {
  arches = ["x86_64"]
  rpm {
    spec = "dkms-rtl8821cu.spec"
  }
  labels {
    nightly = 3
    group = "rtl8821cu"
  }
}
