project pkg {
	rpm {
		spec = "hid-fanatecff-kmod.spec"
	}
	labels {
		nightly = 3
		mock = 1
		group = "hid-fanatecff"
	}
}
