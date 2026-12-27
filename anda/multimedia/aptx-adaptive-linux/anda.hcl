project pkg {
  rpm {
    spec = "aptx-adaptive-linux.spec"
    extra_repos = ["https://repos.fyralabs.com/terrarawhide-multimedia"]
  }
  labels {
    subrepo = "multimedia"
    mock = 1
  }
}
