project pkg {
        arches = ["x86_64"]
    rpm {
        spec = "dkms-intel-usbio.spec"
    }
    labels {
        nightly = 3
        group = "intel-usbio-drivers"
    }
}
