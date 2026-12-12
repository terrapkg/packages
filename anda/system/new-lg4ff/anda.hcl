project pkg {
	arches = ["x86_64"]
	rpm {
		spec = "new-lg4ff-kmod.spec"
	}
	labels {
		mock = 1
		nightly = 4
	}
}
