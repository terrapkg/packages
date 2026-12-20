project pkg {
        arches = ["x86_64"]
    rpm {
        spec = "intel-ipu6-drivers.spec"
    }
    labels {
        nightly = 2
        group = "intel-ipu6-drivers"
    }
}
