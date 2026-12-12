project pkg {
  rpm {
    spec = "rtl8821cu-kmod.spec"
  }
  labels {
    nightly = 3
    mock = 1
    group = "rtl8821cu"
  }
}
