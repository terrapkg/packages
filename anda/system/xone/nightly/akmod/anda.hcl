project pkg {
	rpm {
		spec = "xone-nightly-kmod.spec"
	}
	labels {
		nightly = 1
		mock = 1
		group = "xone-nightly"
	}
}
