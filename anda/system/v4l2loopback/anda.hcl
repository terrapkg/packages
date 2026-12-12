project pkg {
        arches = ["x86_64", "aarch64"]
    rpm {
        spec = "v4l2loopback-kmod.spec"
    }
	labels {
		mock = 1
	}
}
