project pkg {
	arches = ["x86_64"]
	rpm {
		spec = "t150-driver-kmod.spec"
	}
	labels {
		mock = 1
		nightly = 2
	}
}
