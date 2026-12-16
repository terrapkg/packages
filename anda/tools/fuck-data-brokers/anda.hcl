project pkg {
    arches = ["aarch64"]
  rpm {
    spec = "fuck-data-brokers.spec"
  }
  labels {
    nightly = 4
  }
}
