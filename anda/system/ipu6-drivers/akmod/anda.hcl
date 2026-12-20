project pkg {
        arches = ["x86_64"]
    rpm {
        spec = "intel-ipu6-kmod.spec"
    }
    labels {
        nightly = 2
        mock = 1
        group = "intel-ipu6-drivers"
    }
}
