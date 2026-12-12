project pkg {
	rpm {
		spec = "xonedo-nightly-kmod.spec"
	}
	labels {
		nightly = 2
		mock = 1
		group = "xonedo-nightly"
	}
}
