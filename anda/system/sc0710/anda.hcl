project pkg {
        arches = ["x86_64"]
	rpm {
		spec = "sc0710-kmod.spec"
	}
	labels {
		mock = 1
		nightly = 3
	}
}
