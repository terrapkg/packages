project pkg {
	arches = ["x86_64"]
	rpm {
		spec = "openrazer-kmod.spec"
	}
	labels {
		nightly = 3
		mock = 1
		group = "openrazer"
	}
}
