project pkg {
    arches = ["x86_64"]
    rpm {
        spec = "intel-usbio-kmod.spec"
    }
    labels {
        nightly = 3
        mock = 1
        group = "intel-usbio-drivers"
    }
}
