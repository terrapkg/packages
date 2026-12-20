project pkg {
        arches = ["x86_64"]
    rpm {
        spec = "dkms-intel-ipu6.spec"
    }
    labels {
        nightly = 2
        mock = 1
        group = "intel-ipu6-drivers"
    }
}
