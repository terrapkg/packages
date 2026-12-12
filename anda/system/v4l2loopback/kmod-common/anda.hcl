project pkg {
    arches = ["x86_64", "aarch64"]
    rpm {
        spec = "v4l2loopback.spec"
    }
    labels {
        group = "v4l2loopback"
    }
}
