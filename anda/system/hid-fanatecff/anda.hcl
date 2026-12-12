project pkg {
	arches = ["x86_64"]
	rpm {
		spec = "hid-fanatecff-kmod.spec"
	}
	labels {
		mock = 1
		nightly = 3
	}
}
