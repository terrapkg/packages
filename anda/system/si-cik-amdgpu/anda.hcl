project pkg {
    arches = ["x86_64"]
  rpm {
    spec = "si-cik-amdgpu.spec"
  }
  labels {
    oglyad_ignore = "no-autoupdate"
  }
}
